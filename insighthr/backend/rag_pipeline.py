"""RAG pipeline: chunk HR documents -> embed (Gemini) -> store (ChromaDB) -> retrieve -> answer."""

import glob
import os

import chromadb
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOCS_DIR = os.path.join(BASE_DIR, "docs")
CHROMA_DIR = os.path.join(BASE_DIR, "chroma_db")
COLLECTION = "hr_policies"

EMBED_MODEL = os.getenv("EMBED_MODEL", "gemini-embedding-001")
CHAT_MODEL = os.getenv("CHAT_MODEL", "gemini-2.5-flash")
# Cosine distance: lower = more similar. Chunks farther than this are ignored.
MAX_DISTANCE = float(os.getenv("MAX_DISTANCE", "0.65"))

CHUNK_WORDS = 200
CHUNK_OVERLAP = 40
TOP_K = 4

NOT_FOUND = "I couldn't find that in the HR policy documents. Please check with the HR team."

_api_key = os.getenv("GEMINI_API_KEY")
if not _api_key:
    raise RuntimeError("GEMINI_API_KEY is missing. Copy .env.example to .env and add your key.")

client = genai.Client(api_key=_api_key)
chroma = chromadb.PersistentClient(path=CHROMA_DIR)


# ---------- Embeddings ----------
def embed(texts, task_type):
    """Embed a list of texts in batches. task_type: RETRIEVAL_DOCUMENT or RETRIEVAL_QUERY."""
    vectors = []
    for i in range(0, len(texts), 50):
        batch = texts[i : i + 50]
        res = client.models.embed_content(
            model=EMBED_MODEL,
            contents=batch,
            config=types.EmbedContentConfig(task_type=task_type),
        )
        vectors.extend(e.values for e in res.embeddings)
    return vectors


# ---------- Loading and chunking ----------
def read_file(path):
    if path.lower().endswith(".pdf"):
        from pypdf import PdfReader

        reader = PdfReader(path)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    with open(path, encoding="utf-8") as f:
        return f.read()


def chunk_text(text, size=CHUNK_WORDS, overlap=CHUNK_OVERLAP):
    """Split text into overlapping word windows so meaning isn't cut at the edges."""
    words = text.split()
    if not words:
        return []
    step = size - overlap
    return [" ".join(words[i : i + size]) for i in range(0, len(words), step)]


# ---------- Ingestion ----------
def ingest_documents(reset=False, folder=DOCS_DIR):
    """Read every .txt/.md/.pdf in `folder`, chunk, embed, and store in ChromaDB."""
    if reset:
        try:
            chroma.delete_collection(COLLECTION)
        except Exception:
            pass

    col = chroma.get_or_create_collection(COLLECTION, metadata={"hnsw:space": "cosine"})

    paths = []
    for pattern in ("*.txt", "*.md", "*.pdf"):
        paths += glob.glob(os.path.join(folder, pattern))

    ids, docs, metas = [], [], []
    for path in sorted(paths):
        name = os.path.basename(path)
        for i, piece in enumerate(chunk_text(read_file(path))):
            ids.append(f"{name}-{i}")
            docs.append(piece)
            metas.append({"source": name, "chunk": i})

    if not docs:
        return 0

    col.upsert(
        ids=ids,
        documents=docs,
        metadatas=metas,
        embeddings=embed(docs, "RETRIEVAL_DOCUMENT"),
    )
    return len(docs)


def collection_size():
    try:
        return chroma.get_collection(COLLECTION).count()
    except Exception:
        return 0


# ---------- Retrieval + generation ----------
def retrieve(question, k=TOP_K):
    col = chroma.get_collection(COLLECTION)
    query_vec = embed([question], "RETRIEVAL_QUERY")
    res = col.query(
        query_embeddings=query_vec,
        n_results=k,
        include=["documents", "metadatas", "distances"],
    )
    hits = []
    for doc, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0]):
        if dist <= MAX_DISTANCE:
            hits.append({"text": doc, "source": meta["source"], "distance": round(dist, 3)})
    return hits

import time


def generate_with_retry(prompt, attempts=4):
    """Retry on temporary overload (503/UNAVAILABLE) with growing waits: 2s, 4s, 8s."""
    for i in range(attempts):
        try:
            return client.models.generate_content(model=CHAT_MODEL, contents=prompt)
        except Exception as e:
            temporary = "UNAVAILABLE" in str(e) or "503" in str(e) or "429" in str(e)
            if temporary and i < attempts - 1:
                time.sleep(2 ** (i + 1))
                continue
            raise


def answer(question):
    """Return {'answer': str, 'sources': [filenames]} grounded only in retrieved chunks."""
    hits = retrieve(question)
    if not hits:
        return {"answer": NOT_FOUND, "sources": []}

    context = "\n\n".join(f"[{h['source']}]\n{h['text']}" for h in hits)
    prompt = (
        "You are an HR assistant. Answer the question using ONLY the context below. "
        "If the context does not contain the answer, reply exactly: "
        f"\"{NOT_FOUND}\" Keep the answer clear and concise.\n\n"
        f"Context:\n{context}\n\nQuestion: {question}"
    )
    reply = generate_with_retry(prompt)
    text = (reply.text or "").strip() or NOT_FOUND
    sources = [] if text == NOT_FOUND else sorted({h["source"] for h in hits})
    return {"answer": text, "sources": sources}
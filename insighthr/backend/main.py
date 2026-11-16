"""FastAPI backend. Run with: uvicorn main:app --reload --port 8000"""

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from rag_pipeline import answer, collection_size, ingest_documents


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Build the index automatically on first run if it's empty.
    if collection_size() == 0:
        print("ChromaDB is empty. Indexing documents in ./docs ...")
        print(f"Indexed {ingest_documents()} chunks.")
    yield


app = FastAPI(title="InsightHR", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Query(BaseModel):
    question: str


@app.get("/health")
def health():
    return {"status": "ok", "chunks_indexed": collection_size()}


@app.post("/chat")
def chat(q: Query):
    question = q.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")
    if len(question) > 1000:
        raise HTTPException(status_code=400, detail="Question is too long (max 1000 characters).")
    try:
        return answer(question)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Could not generate an answer: {e}")

# InsightHR - RAG-based HR Policy Assistant

An LLM-powered assistant that answers HR policy questions using Retrieval-Augmented Generation.

## Architecture

User -> React chat UI -> FastAPI -> ChromaDB (semantic retrieval) -> Gemini -> Answer + sources

1. **Ingestion:** policy files in `backend/docs/` are split into overlapping chunks, embedded with Gemini embeddings, and stored in a persistent ChromaDB collection.
2. **Query:** the question is embedded, the top-k closest chunks are retrieved from ChromaDB.
3. **Generation:** Gemini answers using only the retrieved context. If nothing relevant is found, it says so instead of guessing.

## Setup

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Windows (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env         # then add your GEMINI_API_KEY
python prepare_data.py         # builds ChromaDB from ./docs
uvicorn main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:5173

## Using your own documents
Put `.md`, `.txt` or `.pdf` files in `backend/docs/` and run `python prepare_data.py` again.

## Tunable settings
Chunk size, overlap and top-k are constants at the top of `rag_pipeline.py`. `MAX_DISTANCE` (env var) controls how similar a chunk must be to count as relevant.

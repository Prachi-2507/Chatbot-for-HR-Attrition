"""One-command local setup: build ChromaDB from the HR policy documents in ./docs."""

from rag_pipeline import ingest_documents

if __name__ == "__main__":
    print("Building ChromaDB from HR policy documents...")
    n = ingest_documents(reset=True)
    print(f"Done. Indexed {n} policy chunks.")

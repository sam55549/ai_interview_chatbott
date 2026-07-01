"""
Chunk and embed the interview corpus into the local vector store.

Run once (or whenever data/interview_corpus/ changes):
    python -m rag.ingest
"""
import os
import glob
from rag.store import embedder, collection

CORPUS_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "interview_corpus")
CHUNK_SIZE = 800  # characters, roughly 150-200 tokens
CHUNK_OVERLAP = 100


def chunk_text(text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> list[str]:
    """Simple sliding-window chunker."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end].strip())
        start += chunk_size - overlap
    return [c for c in chunks if c]


def ingest_corpus():
    files = glob.glob(os.path.join(CORPUS_DIR, "*.md")) + glob.glob(os.path.join(CORPUS_DIR, "*.txt"))
    if not files:
        print(f"No corpus files found in {CORPUS_DIR}. Add .md or .txt files first.")
        return

    all_chunks, all_ids = [], []
    for filepath in files:
        filename = os.path.basename(filepath)
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()
        chunks = chunk_text(text)
        for i, chunk in enumerate(chunks):
            all_chunks.append(chunk)
            all_ids.append(f"{filename}::chunk{i}")

    if not all_chunks:
        print("No content to ingest.")
        return

    print(f"Embedding {len(all_chunks)} chunks from {len(files)} files...")
    embeddings = embedder.encode(all_chunks, show_progress_bar=True).tolist()

    # Chroma upsert avoids duplicate errors on re-run
    collection.upsert(documents=all_chunks, embeddings=embeddings, ids=all_ids)
    print(f"Ingested {len(all_chunks)} chunks into the vector store.")


if __name__ == "__main__":
    ingest_corpus()

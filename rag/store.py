"""Shared embedding model and vector store, used by ingest.py, retriever.py, and ats/scorer.py."""
import os
from sentence_transformers import SentenceTransformer
import chromadb

_DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "vectorstore")

embedder = SentenceTransformer("all-MiniLM-L6-v2")  # ~80MB, CPU-friendly, fine on 8GB RAM

_client = chromadb.PersistentClient(path=_DATA_DIR)
collection = _client.get_or_create_collection("interview_corpus")

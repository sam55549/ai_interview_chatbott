from rag.store import embedder, collection


def retrieve(query: str, k: int = 4) -> list[str]:
    """Return the top-k most relevant corpus chunks for a query."""
    if collection.count() == 0:
        return []
    q_emb = embedder.encode([query]).tolist()
    results = collection.query(query_embeddings=q_emb, n_results=min(k, collection.count()))
    return results["documents"][0] if results["documents"] else []

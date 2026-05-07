def retrieve_context(collection_id: int, question: str) -> list[str]:
    # Stub for v1: replace with pgvector query over chunk embeddings.
    return [
        f"Collection {collection_id}: relevant chunk placeholder for '{question}'",
    ]


from app.db.vector_store import client, COLLECTION_NAME
from app.services.embedding_service import generate_embedding


def search_similar_chunks(
    question: str,
    limit: int = 3
):
    question_embedding = generate_embedding(question)

    search_results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=question_embedding,
        limit=limit,
        with_payload=True
    )

    results = []

    for point in search_results.points:
        results.append({
            "score": point.score,
            "filename": point.payload.get("filename"),
            "chunk_id": point.payload.get("chunk_id"),
            "text": point.payload.get("text")
        })

    return results

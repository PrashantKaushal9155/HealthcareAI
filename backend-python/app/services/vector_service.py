
from qdrant_client import models
from app.db.vector_store import client, COLLECTION_NAME
from app.services.embedding_service import generate_embedding
import uuid


def store_document_chunks(
    chunks: list[str],
    filename: str
):
    points = []

    for index, chunk in enumerate(chunks):

        embedding = generate_embedding(chunk)

        point = models.PointStruct(
            id=str(
                uuid.uuid5(
                    uuid.NAMESPACE_URL,
                    f"{filename}:{index + 1}"
                )
            ),
            vector=embedding,
            payload={
                "filename": filename,
                "chunk_id": index + 1,
                "text": chunk
            }
        )

        points.append(point)

    if points:
        client.upsert(
            collection_name=COLLECTION_NAME,
            points=points
        )

    return {
        "filename": filename,
        "total_chunks_stored": len(points),
        "message": "Document chunks stored successfully."
    }

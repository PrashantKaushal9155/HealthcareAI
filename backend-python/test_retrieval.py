
from app.services.retrieval_service import search_similar_chunks

question = "What is the patient's blood pressure?"

results = search_similar_chunks(
    question=question,
    limit=3
)

print("\nSearch Results:\n")

for result in results:
    print("Similarity Score:", result["score"])
    print("Filename:", result["filename"])
    print("Chunk ID:", result["chunk_id"])
    print("Text:", result["text"])
    print("-" * 50)

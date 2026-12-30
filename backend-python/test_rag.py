
from app.services.rag_service import generate_rag_answer

question = "What is the patient's blood pressure?"

result = generate_rag_answer(question)

print("\nQuestion:", result["question"])
print("\nAI Answer:", result["answer"])

print("\nSources:")

for source in result["sources"]:
    print(
        f"File: {source['filename']} | "
        f"Chunk: {source['chunk_id']} | "
        f"Score: {source['score']}"
    )

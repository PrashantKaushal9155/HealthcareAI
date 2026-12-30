
from google import genai

from app.core.config import GEMINI_API_KEY
from app.services.retrieval_service import search_similar_chunks


client = genai.Client(api_key=GEMINI_API_KEY)


def generate_rag_answer(question: str):

    # Step 1: Retrieve relevant document chunks
    retrieved_chunks = search_similar_chunks(
        question=question,
        limit=3
    )

    if not retrieved_chunks:
        return {
            "question": question,
            "answer": "I couldn't find relevant information in the available documents.",
            "sources": []
        }

    # Step 2: Prepare context from retrieved chunks
    context = "\n\n".join(
        [
            f"Source: {chunk['filename']}, "
            f"Chunk: {chunk['chunk_id']}\n"
            f"Content: {chunk['text']}"
            for chunk in retrieved_chunks
        ]
    )

    # Step 3: Create the prompt
    prompt = f"""
    You are a healthcare document assistant.

    Answer the user's question using ONLY the provided context.

    Rules:
    - Do not invent or assume information.
    - If the answer is not available in the context, say so.
    - Do not provide medical diagnosis or treatment recommendations.
    - Keep the answer simple and clear.

    Context:
    {context}

    User Question:
    {question}
    """

    # Step 4: Generate answer using Gemini
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=prompt
    )

    # Step 5: Return answer and sources
    return {
        "question": question,
        "answer": response.text,
        "sources": retrieved_chunks
    }

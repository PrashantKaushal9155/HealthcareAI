
from sentence_transformers import SentenceTransformer

# Load the model once and reuse it
embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


def generate_embedding(text: str) -> list[float]:
    if not text or not text.strip():
        raise ValueError("Text cannot be empty.")

    embedding = embedding_model.encode(text)

    return embedding.tolist()

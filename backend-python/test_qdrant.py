
from dotenv import load_dotenv
from qdrant_client import QdrantClient
import os

load_dotenv()

client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)

try:
    collections = client.get_collections()

    print("Qdrant connected successfully!")
    print("Available collections:", collections.collections)

except Exception as e:
    print("Qdrant connection failed:", e)

finally:
    client.close()

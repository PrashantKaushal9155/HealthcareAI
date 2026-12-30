from app.db.vector_store import client, COLLECTION_NAME, create_collection

client.delete_collection(COLLECTION_NAME)
print("Old collection deleted.")

print(create_collection())
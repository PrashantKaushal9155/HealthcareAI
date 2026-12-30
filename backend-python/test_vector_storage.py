
from app.services.vector_service import store_document_chunks
from app.db.vector_store import client, COLLECTION_NAME

sample_chunks = [
    "Patient blood pressure is 120/80 mmHg.",
    "Patient glucose level is 95 mg/dL.",
    "Patient hemoglobin level is 14 g/dL."
]

result = store_document_chunks(
    chunks=sample_chunks,
    filename="sample_medical_report.pdf"
)

print(result)

info = client.get_collection(COLLECTION_NAME)

print("Total vectors stored:", info.points_count)
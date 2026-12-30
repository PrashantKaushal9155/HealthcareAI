
from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.document_service import extract_text_from_pdf
from app.services.chunking_service import split_text_into_chunks
from app.services.vector_service import store_document_chunks

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    try:
        file_content = await file.read()

        if not file_content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty."
            )

        # 1. Extract text from PDF
        extracted_data = extract_text_from_pdf(file_content)

        full_text = extracted_data["full_text"]

        if not full_text.strip():
            raise HTTPException(
                status_code=422,
                detail="No readable text found in the PDF."
            )

        # 2. Split extracted text into chunks
        chunks = split_text_into_chunks(
            full_text,
            chunk_size=1000,
            chunk_overlap=200
        )

        # 3. Generate embeddings and store in Qdrant
        storage_result = store_document_chunks(
            chunks=chunks,
            filename=file.filename
        )

        return {
            "filename": file.filename,
            "total_pages": extracted_data["total_pages"],
            "total_chunks": len(chunks),
            "stored_chunks": storage_result["total_chunks_stored"],
            "message": "Document uploaded and processed successfully."
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to process and store the uploaded document."
        )

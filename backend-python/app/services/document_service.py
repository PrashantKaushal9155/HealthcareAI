
from io import BytesIO
from pypdf import PdfReader
from app.services.chunking_service import split_text_into_chunks


def extract_text_from_pdf(file_content: bytes):
    pdf_stream = BytesIO(file_content)

    reader = PdfReader(pdf_stream)

    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        extracted_pages.append({
            "page_number": page_number,
            "text": text
        })

    return {
        "total_pages": len(reader.pages),
        "pages": extracted_pages,
        "full_text": "\n".join(
            page["text"] for page in extracted_pages
        )
    }

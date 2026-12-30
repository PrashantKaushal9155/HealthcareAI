
from fastapi import FastAPI

from app.api.routes.document_routes import router as document_router
from app.api.routes.chat_routes import router as chat_router


app = FastAPI(
    title="Healthcare AI - RAG Service",
    description="AI-powered healthcare document processing and question answering",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Healthcare AI RAG Service is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "RAG Service"
    }


app.include_router(document_router)
app.include_router(chat_router)

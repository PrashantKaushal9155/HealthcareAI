
import logging
from fastapi import APIRouter, HTTPException

from google.genai.errors import ServerError

from app.schemas.chat_schema import ChatRequest
from app.services.rag_service import generate_rag_answer

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post("/ask")
def ask_question(request: ChatRequest):

    try:
        return generate_rag_answer(request.question)

    except ServerError as e:
        logger.exception("Gemini API error")

        if getattr(e, "code", None) == 503:
            raise HTTPException(
                status_code=503,
                detail="Gemini is temporarily overloaded. Please try again shortly."
            )

        raise HTTPException(
            status_code=502,
            detail="The AI service is temporarily unavailable."
        )

    except Exception:
        logger.exception("Error while generating RAG answer")

        raise HTTPException(
            status_code=500,
            detail="Unable to generate an answer."
        )

from fastapi import APIRouter, HTTPException
from app.models.chat_models import ChatRequest
from app.models.response_models import ChatResponse
from app.services.conversation_service import process_chat
from app.services.llm_service import LLMServiceError

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/", response_model=ChatResponse)
def chat_with_ai(payload: ChatRequest):
    try:
        history = [msg.model_dump() for msg in payload.history] if payload.history else []
        reply = process_chat(payload.message, history)
        return ChatResponse(reply=reply)
    except LLMServiceError as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

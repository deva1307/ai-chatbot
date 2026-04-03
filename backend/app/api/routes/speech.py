from fastapi import APIRouter
from app.models.chat_models import SpeechRequest

router = APIRouter(prefix="/speech", tags=["Speech"])

@router.post("/transcribe")
def transcribe(payload: SpeechRequest):
    return {"text": payload.text}
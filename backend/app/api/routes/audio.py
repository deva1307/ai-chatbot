from fastapi import APIRouter
from app.models.chat_models import SpeechRequest

router = APIRouter(prefix="/audio", tags=["Audio"])

@router.post("/reply")
def audio_reply(payload: SpeechRequest):
    return {"speakText": payload.text}
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes.chat import router as chat_router
from app.api.routes.speech import router as speech_router
from app.api.routes.audio import router as audio_router

app = FastAPI(title="AI Chatbox API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)
app.include_router(speech_router)
app.include_router(audio_router)

@app.get("/")
def root():
    return {"message": "AI Chatbox backend is running"}

@app.get("/health")
def health():
    return {"status": "ok", "service": "backend"}
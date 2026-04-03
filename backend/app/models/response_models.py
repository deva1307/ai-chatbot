from pydantic import BaseModel

class ChatResponse(BaseModel):
    reply: str

class HealthResponse(BaseModel):
    status: str
    service: str
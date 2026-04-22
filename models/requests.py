from pydantic import BaseModel, Field
from typing import List

class Message(BaseModel):
    role: str 
    content: str

class ChatRequest(BaseModel):
    message: str
    history: List[Message] = []
    persona: str = "친절한 AI 어시스턴트"

class TranslateReq(BaseModel):
    text: str = Field(..., min_length=1, max_length=2000)
    source_lang: str = Field("ko")
    target_langs: List[str] = Field(["en"])
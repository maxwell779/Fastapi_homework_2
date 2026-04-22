from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import anthropic, os
from dotenv import load_dotenv
load_dotenv()
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
app = FastAPI()
class Message(BaseModel):
    role: str # "user" 또는 "assistant"
    content: str
class ChatRequest(BaseModel):
    message: str
    history: List[Message] = []
    persona: str = "친절한 AI 어시스턴트"
@app.post("/ai/chat")
async def chat(req: ChatRequest):
    # 최근 10개 대화 + 새 메시지
    messages = [{"role": m.role, "content": m.content}
                for m in req.history[-10:]]
    messages.append({"role": "user", "content": req.message})
    msg = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system=f"{req.persona}. 항상 한국어로 답변.",
        messages=messages
        )
    reply = msg.content[0].text
    return {
        "reply": reply,
        "persona": req.persona,
        # 다음 요청 때 이 history 를 그대로 보내면 됨
        "history": messages + [{"role":"assistant","content":reply}]
        }
from fastapi import APIRouter
from models.requests import ChatRequest
from services.ai_client import ai_service

router = APIRouter()

@router.post("/chat")
async def chat(req: ChatRequest):
    # 최근 10개 대화 유지 로직
    messages = [{"role": m.role, "content": m.content} for m in req.history[-10:]]
    
    full_messages = [{"role": "system", "content": f"{req.persona}. 항상 한국어로 답변해줘."}]
    full_messages.extend(messages)
    full_messages.append({"role": "user", "content": req.message})

    reply = await ai_service.get_chat_response(full_messages)

    return {
        "reply": reply,
        "history": messages + [
            {"role": "user", "content": req.message},
            {"role": "assistant", "content": reply}
        ]
    }
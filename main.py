from fastapi import FastAPI
from routers import sentiment, translate, chatbot

app = FastAPI(title="AI Multi-Service API")

# 라우터 등록
app.include_router(sentiment.router, prefix="/ai", tags=["Sentiment"])
app.include_router(translate.router, prefix="/ai", tags=["Translate"])
app.include_router(chatbot.router, prefix="/ai", tags=["Chat"])

@app.get("/")
async def health_check():
    return {"status": "ok", "message": "AI 서비스가 정상 작동 중입니다."}
from fastapi import FastAPI, Query
from pydantic import BaseModel
app = FastAPI()
POS = ["좋아","행복","최고","훌륭","감사","기뻐","즐거","사랑"]
NEG = ["싫어","최악","나빠","슬퍼","화나","짜증","실망","힘들"]
class SentimentResult(BaseModel):
    text: str
    sentiment: str # 긍정 / 부정 / 중립
    score: float # 0.0 ~ 1.0
    keywords: list
@app.get("/ai/sentiment", response_model=SentimentResult)
def analyze_sentiment(
    text: str = Query(..., min_length=1, max_length=200,
                      description="감정 분석할 텍스트 (최대 200자)")
    ):
    pos = sum(1 for w in POS if w in text)
    neg = sum(1 for w in NEG if w in text)
    if pos > neg:
        label = "긍정"
        score = min(0.5 + pos * 0.15, 1.0)
        found = [w for w in POS if w in text]
    elif neg > pos:
        label = "부정"
        score = min(0.5 + neg * 0.15, 1.0)
        found = [w for w in NEG if w in text]
    else:
        label = "중립"
        score = 0.5
        found = []
    return SentimentResult(text=text, sentiment=label,score=round(score,3), keywords=found)
# GET /ai/sentiment?text=오늘 정말 행복하고 즐거운 날이에요!
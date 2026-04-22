from fastapi import APIRouter, Query
from models.response import SentimentResult
from services.ai_client import ai_service

router = APIRouter()

@router.get("/sentiment", response_model=SentimentResult)
async def analyze_sentiment(text: str = Query(..., min_length=1, max_length=200)):
    system_prompt = """
    너는 문장의 감정을 분석하는 전문가야. 결과는 반드시 JSON 형식으로만 답변해.
    {"sentiment": "긍정/부정/중립", "score": 0.0~1.0, "keywords": []}
    """
    
    result_data = await ai_service.get_json_response(system_prompt, f"분석: {text}")

    return SentimentResult(
        text=text,
        sentiment=result_data.get("sentiment", "중립"),
        score=result_data.get("score", 0.5),
        keywords=result_data.get("keywords", [])
    )
from pydantic import BaseModel
from typing import List, Dict, Any

class SentimentResult(BaseModel):
    text: str
    sentiment: str
    score: float
    keywords: List[str]

class TranslateResponse(BaseModel):
    original_text: str
    source_language: str
    translations: Dict[str, Any]
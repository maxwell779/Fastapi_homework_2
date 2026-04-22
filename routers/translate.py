from fastapi import APIRouter, HTTPException
from models.requests import TranslateReq
from models.response import TranslateResponse
from services.ai_client import ai_service

router = APIRouter()

LANGS = {"ko": "Korean", "en": "English", "ja": "Japanese", "zh": "Chinese", "fr": "French"}

@router.post("/translate", response_model=TranslateResponse)
async def translate(req: TranslateReq):
    if req.source_lang not in LANGS:
        raise HTTPException(status_code=400, detail="지원하지 않는 원문 언어")

    results = {}
    for target in req.target_langs:
        if target not in LANGS: continue
        
        prompt = f"Translate from {LANGS[req.source_lang]} to {LANGS[target]}: {req.text}"
        reply = await ai_service.get_chat_response([
            {"role": "system", "content": "전문 번역가. 번역 결과만 반환."},
            {"role": "user", "content": prompt}
        ])
        results[target] = {"translated": reply}

    return TranslateResponse(
        original_text=req.text,
        source_language=LANGS[req.source_lang],
        translations=results
    )
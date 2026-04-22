from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List
import anthropic, os
from dotenv import load_dotenv
load_dotenv()
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
app = FastAPI()
LANGS = {"ko":"Korean","en":"English",
         "ja":"Japanese","zh":"Chinese","fr":"French"}
class TranslateReq(BaseModel):
    text: str = Field(..., min_length=1, max_length=2000)
    source_lang: str = Field("ko")
    target_langs: List[str] = Field(["en"])
@app.post("/ai/translate")
async def translate(req: TranslateReq):
    results = {}
    for target in req.target_langs:
        if target not in LANGS:
            results[target] = {"error": "지원하지 않는 언어"}
            continue
        msg = client.messages.create(
            model="claude-haiku-4-5", # 번역은 빠른 모델
            max_tokens=1024,
            system="전문 번역가. 번역문만 반환.",
            messages=[{
                "role": "user",
                "content": (f"Translate from "
                            f"{LANGS[req.source_lang]} "
                            f"to {LANGS[target]}:"
                            f"{req.text}")
                }]
            )
        results[target] = {"translated": msg.content[0].text}
    return {"original": req.text, "translations": results}
import os
import json
from openai import AsyncOpenAI
from dotenv import load_dotenv

load_dotenv()

class AIService:
    def __init__(self):
        # 중앙 집중식 클라이언트 관리
        self.client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.default_model = "gpt-4o-mini"

    async def get_chat_response(self, messages, model=None):
        """일반 챗봇 응답 생성"""
        response = await self.client.chat.completions.create(
            model=model or self.default_model,
            messages=messages,
            max_tokens=1024
        )
        return response.choices[0].message.content

    async def get_json_response(self, system_prompt, user_prompt):
        """JSON 모드를 사용한 구조화된 응답 생성 (감정 분석 등)"""
        response = await self.client.chat.completions.create(
            model=self.default_model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)

# 싱글톤 인스턴스 생성
ai_service = AIService()
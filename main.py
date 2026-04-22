from fastapi import FastAPI
from routers import sentiment, translate, chatbot
import os
from dotenv import load_dotenv
from openai import OpenAI

app = FastAPI()
app.include_router(sentiment.router, prefix="/ai")
app.include_router(translate.router, prefix="/ai")
app.include_router(chatbot.router, prefix="/ai")

load_dotenv() # .env 파일 로드
API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=API_KEY)

response = client.responses.create(
    model="gpt-5.4-miini",
    input="대한민국의 수도는?"
)

print(response.output_text)
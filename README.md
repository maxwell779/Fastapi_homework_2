# 🤖 AI Multi-Service API Server

FastAPI와 OpenAI API를 활용하여 구축한 통합 AI 서비스 백엔드 서버입니다. 본 프로젝트는 감정 분석, 다국어 번역, 그리고 사용자 정의 페르소나 기반의 챗봇 기능을 제공합니다.

## 📂 프로젝트 구조 (Project Structure)

본 프로젝트는 유지보수와 기능 확장을 용이하게 하기 위해 **계층형 아키텍처(Layered Architecture)**로 설계되었습니다.

```text
my_ai_project/
├── main.py              # FastAPI 앱 생성 및 라우터 등록
├── .env                 # API 키 관리 (보안을 위해 Git 제외)
├── .gitignore           # .env, 가상환경(venv) 등 제외 설정
├── requirements.txt     # 설치 필요한 패키지 목록
│
├── routers/             # 엔드포인트 분리 (기능별 라우터)
│   ├── sentiment.py     # 감정분석 엔드포인트
│   ├── translate.py     # 번역 엔드포인트
│   └── chatbot.py       # 챗봇 엔드포인트
│
├── models/              # Pydantic 데이터 모델 모음
│   ├── requests.py      # 요청(Request) 데이터 스키마
│   └── responses.py     # 응답(Response) 데이터 스키마
│
└── services/            # 비즈니스 로직 및 외부 API 통신
    └── ai_client.py     # OpenAI API 호출 통합 관리


🛠 주요 기능 (Key Features)
1. 지능형 챗봇 (/ai/chat)
문맥 유지: 최근 10개의 대화 내역을 포함하여 이전 대화의 흐름을 기억하고 답변합니다.

페르소나 설정: 사용자 요청에 따라 AI의 성격과 답변 스타일을 동적으로 변경할 수 있습니다.

2. 문맥 감정 분석 (/ai/sentiment)
AI 기반 분석: 단순 단어 매칭 방식이 아닌, AI 모델을 사용하여 문장의 전체적인 맥락과 감정을 파악합니다.

상세 결과: 긍정/부정/중립 판정 결과와 함께 감정 강도(Score), 주요 키워드를 JSON 형식으로 반환합니다.

3. 다국어 번역 서비스 (/ai/translate)
다중 언어 지원: 한국어, 영어, 일본어, 중국어, 프랑스어 간의 상호 번역을 지원합니다.

일괄 번역: 하나의 원문을 한 번의 요청으로 여러 목적 언어로 동시에 번역할 수 있습니다.
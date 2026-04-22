import streamlit as st
import requests

# FastAPI 서버 주소
BASE_URL = "http://127.0.0.1:8000/ai"

st.set_page_config(page_title="AI 통합 서비스 대시보드", layout="wide")
st.title("🤖 AI Multi-Service Dashboard")

# 사이드바에서 기능 선택
menu = st.sidebar.selectbox("기능 선택", ["💬 챗봇", "🎭 감정 분석", "🌐 다국어 번역"])

# --- 1. 챗봇 기능 ---
if menu == "💬 챗봇":
    st.header("AI 챗봇")
    
    # 대화 기록 초기화
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    persona = st.text_input("AI 페르소나 설정", value="친절한 AI 어시스턴트")
    user_input = st.chat_input("메시지를 입력하세요...")

    if user_input:
        # FastAPI 서버로 요청 전송
        payload = {
            "message": user_input,
            "history": st.session_state.chat_history,
            "persona": persona
        }
        response = requests.post(f"{BASE_URL}/chat", json=payload)
        
        if response.status_code == 200:
            result = response.json()
            # 서버가 돌려준 업데이트된 history로 갱신
            st.session_state.chat_history = result["history"]
        else:
            st.error("서버 연결에 실패했습니다.")

    # 대화 내용 출력
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

# --- 2. 감정 분석 기능 ---
elif menu == "🎭 감정 분석":
    st.header("감정 분석기")
    text_to_analyze = st.text_area("분석할 문장을 입력하세요 (최대 200자)", height=100)
    
    if st.button("분석하기"):
        # GET 방식으로 파라미터 전송
        params = {"text": text_to_analyze}
        response = requests.get(f"{BASE_URL}/sentiment", params=params)
        
        if response.status_code == 200:
            res = response.json()
            col1, col2, col3 = st.columns(3)
            col1.metric("결과", res["sentiment"])
            col2.metric("점수", res["score"])
            col3.write(f"**핵심 키워드:** {', '.join(res['keywords'])}")
        else:
            st.error("분석 중 오류가 발생했습니다.")

# --- 3. 다국어 번역 기능 ---
elif menu == "🌐 다국어 번역":
    st.header("다국어 번역기")
    source_text = st.text_area("번역할 원문을 입력하세요", height=150)
    
    langs = {"ko": "한국어", "en": "영어", "ja": "일본어", "zh": "중국어", "fr": "프랑스어"}
    source_lang = st.selectbox("출발 언어", list(langs.keys()), format_func=lambda x: langs[x])
    target_langs = st.multiselect("목적 언어 (여러 개 선택 가능)", list(langs.keys()), default=["en"])

    if st.button("번역하기"):
        # JSON 형태로 데이터 전송
        payload = {
            "text": source_text,
            "source_lang": source_lang,
            "target_langs": target_langs
        }
        response = requests.post(f"{BASE_URL}/translate", json=payload)
        
        if response.status_code == 200:
            translations = response.json()["translations"]
            for lang, data in translations.items():
                st.subheader(f"📍 {langs[lang]} 번역 결과")
                st.info(data.get("translated", "번역 실패"))
        else:
            st.error("번역 서버 응답 오류")
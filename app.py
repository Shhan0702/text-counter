import streamlit as st
import google.generativeai as genai
from PIL import Image

# 1. 찾을 문구 설정 (원하는 문구로 수정하세요)
TARGET_TEXT = "처치"

st.set_page_config(page_title="이미지 문구 카운터", page_icon="🔍")
st.title("🔍 이미지 문구 카운터")

# API 키 연결
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-2.5-flash")

uploaded_file = st.file_uploader("이미지를 올려주세요", type=["png", "jpg", "jpeg", "webp"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="업로드된 이미지", use_container_width=True)

    if st.button("개수 세기", type="primary"):
        with st.spinner("이미지를 확인하고 있습니다..."):
            prompt = f"""
            이 이미지에서 '{TARGET_TEXT}'이라는 문구가 총 몇 번 나오는지 정확히 세어줘.
            글자가 흐리거나 작아도 빠짐없이 스캔해줘.
            다른 설명은 절대 쓰지 말고, 오직 최종 개수 숫자만 출력해줘. (예: 5)
            """
            response = model.generate_content([prompt, image])
            st.success("확인 완료!")
            st.metric(label=f"'{TARGET_TEXT}' 개수", value=f"{response.text.strip()}개")

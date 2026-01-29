import streamlit as st
import instaloader
import re

# ... (상단 설정 생략) ...

# 세션 관리 (로그인 정보를 서버 메모리에 유지)
if "L" not in st.session_state:
    st.session_state.L = instaloader.Instaloader()

# 로그인을 해야 에러 확률이 90% 이상 줄어듭니다!
with st.sidebar:
    st.subheader("🔑 보안 로그인")
    user_id = st.text_input("인스타 ID")
    password = st.text_input("비밀번호", type="password")
    if st.button("로그인 진행"):
        try:
            st.session_state.L.login(user_id, password)
            st.success("로그인 성공! 이제 에러 없이 다운로드 가능합니다.")
        except Exception as e:
            st.error(f"로그인 실패: {e}")

# ... (다운로드 실행 부분) ...
if st.button("콘텐츠 분석 시작"):
    try:
        # 로그인이 된 상태의 L(context)을 사용합니다.
        post = instaloader.Post.from_shortcode(st.session_state.L.context, shortcode)
        # ... 이하 다운로드 로직
    except instaloader.exceptions.BadResponseException:
        st.error("❌ 인스타그램이 접속을 차단했습니다. 사이드바에서 로그인을 먼저 해주세요!")

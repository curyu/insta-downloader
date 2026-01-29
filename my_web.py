import streamlit as st
import instaloader

# 1. 웹 화면 꾸미기
st.title("나의 첫 인스타 웹 다운로더")
url = st.text_input("인스타 링크를 여기에 붙여넣으세요!")

# 2. 버튼 클릭 시 동작
if st.button("파일 가져오기"):
    L = instaloader.Instaloader()
    # 링크에서 짧은 코드 추출 (예: p/ABCDE -> ABCDE)
    shortcode = url.split("/")[-2] 
    
    st.write(f"🔍 {shortcode} 분석 중...")
    
    # 서버가 파일을 잠시 내려받음
    post = instaloader.Post.from_shortcode(L.context, shortcode)
    L.download_post(post, target=shortcode)
    
    st.success("준비 완료! (내 컴퓨터의 폴더를 확인해보세요)")
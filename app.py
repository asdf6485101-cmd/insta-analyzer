import streamlit as st

st.title("📊 인스타그램 경쟁사 비교 진단기")
st.write("내 계정과 경쟁사 계정 링크를 입력하면 AI가 비교 리포트를 만들어드려요!")

# 입력창
my_url = st.text_input("내 인스타그램 프로필 링크")
comp_url = st.text_input("경쟁사 인스타그램 프로필 링크")

if st.button("분석 시작하기"):
    if my_url and comp_url:
        with st.spinner("데이터 분석 중... 잠시만 기다려주세요!"):
            st.success("분석 완료!")
            st.markdown("### 🔍 분석 결과 리포트")
            st.write("- 팔로워 비교 분석 내용...")
            st.write("- 추천 콘텐츠 가이드...")
    else:
        st.warning("링크를 모두 입력해 주세요.")

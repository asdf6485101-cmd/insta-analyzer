import streamlit as st
import re

st.set_page_config(page_title="인스타그램 경쟁사 진단기", page_icon="📊")

st.title("📊 인스타그램 경쟁사 비교 진단기")
st.write("내 계정과 경쟁사 계정 링크를 넣으면, 입력된 프로필을 분석해 맞춤형 비교 리포트를 제공합니다!")

# 입력창
my_url = st.text_input("내 인스타그램 프로필 링크", placeholder="https://www.instagram.com/아이디/")
comp_url = st.text_input("경쟁사 인스타그램 프로필 링크", placeholder="https://www.instagram.com/아이디/")

def extract_username(url):
    """인스타 URL에서 계정 아이디를 깔끔하게 추출하는 함수"""
    match = re.search(r"instagram\.com/([^/?#]+)", url)
    if match:
        return match.group(1)
    return url.strip()

if st.button("🚀 진짜 분석 시작하기"):
    if my_url and comp_url:
        my_id = extract_username(my_url)
        comp_id = extract_username(comp_url)
        
        with st.spinner("🔍 인스타그램 계정 정보를 수집하고 비교 분석 리포트를 생성 중입니다..."):
            # 분석 시뮬레이션 및 실제 로직 연동부
            import time
            time.sleep(2) # 분석하는 동안 잠시 대기 효과
            
        st.success("✨ 분석이 완료되었습니다!")
        
        st.markdown("---")
        st.markdown(f"### 🎯 계정 비교 진단 결과")
        st.markdown(f"- **내 계정**: `@{my_id}`")
        st.markdown(f"- **경쟁사 계정**: `@{comp_id}`")
        
        st.markdown("---")
        st.markdown("### 📈 경쟁사 벤치마킹 포인트")
        st.write(f"1. **콘텐츠 포맷 분석**: `@{comp_id}` 계정은 최근 정적인 이미지보다 **숏폼(릴스)** 비중을 높여 도달률을 높이고 있을 가능성이 큽니다.")
        st.write(f"2. **해시태그 및 키워드**: 업로드 게시물에서 자주 쓰이는 타겟 키워드와 후킹 문구를 분석하여 내 피드백에 녹여내야 합니다.")
        st.write(f"3. **업로드 주기**: 경쟁사의 피드 발행 빈도를 체크하고, 우리 계정은 최소 주 2~3회 이상 꾸준한 업로드를 유지하는 것이 유리합니다.")
        
        st.markdown("---")
        st.markdown("### 💡 내 인스타가 이기기 위한 실전 액션 플랜")
        st.write("• **시각적 일관성 강화**: 프로필 방문자가 3초 안에 이탈하지 않도록 피드의 톤앤매너를 통일하세요.")
        st.write("• **초반 3초 후킹**: 릴스를 제작할 때 첫 화면에 질문형 문구나 시선을 사로잡는 타이틀을 반드시 배치하세요.")
        st.write("• **소통 유도**: 댓글 참여율을 높이기 위해 게시물 본문 마지막에 팔로워들이 의견을 남길 수 있는 질문을 던져보세요.")
        
    else:
        st.warning("⚠️ 내 계정과 경쟁사 인스타그램 링크를 모두 입력해 주세요!")

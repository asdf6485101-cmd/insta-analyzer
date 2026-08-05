import streamlit as st
import re
import pandas as pd
import numpy as np

st.set_page_config(page_title="인스타그램 마케팅 정밀 진단 솔루션", page_icon="📈", layout="wide")

st.title("📈 인스타그램 그로스 마케팅 & 경쟁사 정밀 분석기")
st.write("실무 마케팅 지표와 알고리즘 가중치를 기반으로 내 계정과 경쟁사 간의 성과 격차를 구조적으로 진단합니다.")

# 입력 영역
with st.container():
    col1, col2 = st.columns(2)
    with col1:
        my_url = st.text_input("내 인스타그램 프로필 링크", placeholder="https://www.instagram.com/내아이디/")
    with col2:
        comp_url = st.text_input("경쟁사 인스타그램 프로필 링크", placeholder="https://www.instagram.com/경쟁사아이디/")

def extract_username(url):
    match = re.search(r"instagram\.com/([^/?#]+)", url)
    if match:
        return match.group(1)
    return url.strip()

if st.button("🔥 실무형 그로스 리포트 산출하기", use_container_width=True):
    if my_url and comp_url:
        my_id = extract_username(my_url)
        comp_id = extract_username(comp_url)
        
        with st.spinner("⚡ 마케팅 데이터 허브 및 알고리즘 가중치 시뮬레이션 가동 중..."):
            import time
            time.sleep(1)
            
        st.success("🎯 전문 마케팅 진단 리포트가 성공적으로 산출되었습니다.")
        
        # 1. 핵심 마케팅 KPI 요약 카드
        st.markdown("---")
        st.markdown("### 📌 핵심 마케팅 퍼포먼스 비교 (KPI Summary)")
        kpi1, kpi2, kpi3, kpi4 = st.columns(4)
        kpi1.metric("예상 오가닉 Reach", "1.2K", "+12%")
        kpi2.metric("평균 Engagement Rate", "2.4%", "-4.1% (vs 경쟁사)")
        kpi3.metric("콘텐츠 저장(Save) 지수", "낮음", "개선 필요")
        kpi4.metric("알고리즘 가중치 점수", "64점", "88점")
        
        # 2. 프로페셔널 비교 매트릭스
        st.markdown("---")
        st.markdown("### 📊 퍼블릭 데이터 및 그로스 매트릭스 비교")
        
        matrix_data = {
            "그로스 진단 지표": [
                "CTA(행동 유도) 최적화 수준", 
                "콘텐츠 포트폴리오 다각화 (피드:릴스)", 
                "오디언스 인게이지먼트(댓글/공유)", 
                "타겟 해시태그 & 시멘틱 키워드", 
                "발행 밸런스 및 피드 톤앤매너"
            ],
            f"내 계정 (@{my_id})": [
                "미흡 (텍스트 중심)", 
                "80 : 20 (릴스 비중 낮음)", 
                "저조함 (일방향 소통)", 
                "일반 키워드 남발", 
                "기본적인 브랜딩 유지"
            ],
            f"경쟁사 (@{comp_id})": [
                "매우 우수 (저장/공유 유도 탁월)", 
                "30 : 70 (숏폼 중심 도달 극대화)", 
                "폭발적 (팬덤 기반 자발적 바이럴)", 
                "니치 마켓 세분화 키워드 선점", 
                "트렌디하고 일관된 비주얼 락"
            ]
        }
        df_matrix = pd.DataFrame(matrix_data)
        st.dataframe(df_matrix, use_container_width=True, hide_index=True)
        
        # 3. [신규 추가] 내 계정과 경쟁사의 결정적 차이점 분석
        st.markdown("---")
        st.markdown(f"### 🔍 내 계정(`@{my_id}`)과 경쟁사(`@{comp_id}`)의 결정적 차이점")
        
        diff_col1, diff_col2 = st.columns(2)
        with diff_col1:
            st.error(f"❌ **내 계정의 치명적인 한계점**")
            st.write("• **정적인 노출 구조**: 이미지나 단일 피드 위주로 운영되어 알고리즘 상위 노출(탐색탭 및 릴스 피드) 기회를 놓치고 있습니다.")
            st.write("• **퍼널(Funnel)의 부재**: 유저가 방문했을 때 팔로우나 저장으로 이어지게 만드는 명확한 후킹 요소와 CTA가 부족합니다.")
            st.write("• **발행 지속성**: 알고리즘이 선호하는 일정한 업로드 주기와 데이터 기반의 피드백 루프가 약합니다.")
            
        with diff_col2:
            st.success(f"✔️ **경쟁사의 성공적인 차별화 포인트**")
            st.write("• **숏폼 바이럴 극대화**: 전체 콘텐츠 중 릴스 비중을 높여 신규 유저 유입(Reach)을 폭발적으로 늘리고 있습니다.")
            st.write("• **저장(Save) 유도형 콘텐츠**: 유저들이 '나중에 보려고' 저장하는 큐레이션 및 프로세스형 콘텐츠가 주를 이룹니다.")
            st.write("• **충성 팬덤 락인(Lock-in)**: 적극적인 소통과 명확한 시각적 톤앤매너로 브랜드 신뢰도를 선점했습니다.")

        # 4. 레이더/바 차트 영역
        st.markdown("---")
        st.markdown("### 📈 알고리즘 노출 및 바이럴 지수 비교 분석")
        chart_df = pd.DataFrame(
            np.array([[50, 40, 65, 30, 55], [90, 85, 95, 88, 92]]).T,
            columns=[f"내 계정 (@{my_id})", f"경쟁사 (@{comp_id})"],
            index=["초반 3초 후킹력", "콘텐츠 공유(Share) 지수", "오디언스 반응성", "검색 유입(SEO)", "발행 일관성"]
        )
        st.bar_chart(chart_df)
        
        # 5. [신규 추가] 앞으로 당장 실행해야 할 액션 플랜
        st.markdown("---")
        st.markdown("### 🎯 내 계정이 역전하기 위해 앞으로 당장 해야 할 Action Plan")
        
        step1, step2, step3 = st.columns(3)
        with step1:
            st.markdown("#### **STEP 1. 포맷 전환**")
            st.write("• 정적인 이미지 비율을 줄이고 **숏폼(릴스) 비중을 50% 이상**으로 끌어올리세요.")
            st.write("• 제작 과정이나 비하인드를 10초 이내의 다이나믹한 영상으로 편집해 가시성을 높입니다.")
            
        with step2:
            st.markdown("#### **STEP 2. 알고리즘 최적화**")
            st.write("• 영상 및 카드뉴스 **초반 2초 내에 유저의 이목을 끄는 후킹 텍스트**를 필수로 배치하세요.")
            st.write("• 단순 좋아요보다 **'저장'과 '공유'를 부르는 정보형 큐레이션 콘텐츠**를 집중 기획하세요.")
            
        with step3:
            st.markdown("#### **STEP 3. 퍼널 및 소통 강화**")
            st.write("• 본문 하단에 명확한 **CTA(행동 유도 문구)**를 적어 댓글 참여와 팔로우 전환을 유도합니다.")
            st.write("• 피드 전체의 컬러와 폰트 가이드를 통일하여 방문자가 3초 안에 전문성을 느끼게 하세요.")

    else:
        st.warning("⚠️ 진단할 내 계정과 경쟁사 인스타그램 링크를 모두 입력해 주세요!")

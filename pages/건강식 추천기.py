import random

import streamlit as st

st.title("🥗 건강식 추천기")
st.write("오늘의 건강식 메뉴를 간단히 추첨해 드립니다.")

healthy_meals = [
    "구운 채소와 닭가슴살 샐러드",
    "연어 아보카도 볼",
    "퀴노아 야채 비빔밥",
    "닭가슴살 시금치 오믈렛",
    "현미밥과 두부 스테이크",
    "토마토 렌틸콩 스튜",
    "채소 스프와 통밀빵",
    "야채 샐러드와 병아리콩",
    "시금치 버섯 파스타",
    "단호박 샐러드와 닭가슴살"
]

st.markdown("### 오늘의 추천 건강식")

if st.button("추천 받기"):
    recommendation = random.choice(healthy_meals)
    st.success(f"오늘의 건강식 추천: {recommendation}")
else:
    st.info("버튼을 눌러 오늘의 건강식을 추천받아보세요!")

st.write("---")
st.subheader("추천 목록")
st.write("* 구운 채소와 닭가슴살 샐러드\n* 연어 아보카도 볼\n* 퀴노아 야채 비빔밥\n* 닭가슴살 시금치 오믈렛\n* 현미밥과 두부 스테이크\n* 토마토 렌틸콩 스튜\n* 채소 스프와 통밀빵\n* 야채 샐러드와 병아리콩\n* 시금치 버섯 파스타\n* 단호박 샐러드와 닭가슴살")

import streamlit as st
import pandas as pd

st.title("🍽️ 식단 기록장")
st.write("날짜, 음식, 들어간 재료, 칼로리를 기록하고 오늘의 식단을 관리해보세요.")

if "diet_log" not in st.session_state:
    st.session_state.diet_log = []

with st.form(key="diet_form"):
    date = st.date_input("날짜", value=pd.Timestamp("today").date())
    current_weight = st.number_input("현재 체중 (kg)", min_value=0.0, step=0.1, format="%.1f")
    target_weight = st.number_input("목표 체중 (kg)", min_value=0.0, step=0.1, format="%.1f")
    food = st.text_input("음식")
    ingredients = st.text_area("들어간 재료", help="쉼표로 구분하여 입력하세요.")
    calories = st.number_input("칼로리", min_value=0, step=1)
    notes = st.text_area("메모", help="원하는 경우 식단 메모를 추가하세요.")
    submit = st.form_submit_button("기록 추가")

if submit:
    entry = {
        "날짜": date.strftime("%Y-%m-%d"),
        "현재 체중": float(current_weight),
        "목표 체중": float(target_weight),
        "음식": food,
        "재료": ingredients,
        "칼로리": int(calories),
        "메모": notes,
    }
    st.session_state.diet_log.append(entry)
    st.success("식단이 기록되었습니다.")

if st.session_state.diet_log:
    st.subheader("기록된 식단")
    df = pd.DataFrame(st.session_state.diet_log)
    st.dataframe(df)
    total_calories = df["칼로리"].sum()
    st.markdown(f"**총 칼로리:** {total_calories} kcal")
else:
    st.info("아직 기록된 식단이 없습니다. 위에서 새 기록을 추가하세요.")

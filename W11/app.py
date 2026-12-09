import streamlit as st
import pandas as pd

st.metric(
    label="學生人數",
    value=12,
    delta=+2,
    help="與上週相比,學生人數增加了2人。",
    border=True,
)
scores = pd.DataFrame(
    {"name": ["小安", "小華", "小美", "小傑"], "Math": [85, 58, 92, 65]}
)
total = len(scores)
average = scores["Math"].mean()
highest = scores["Math"].max()
st.title("簡易成績 Dashboard")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("學生人數", 12)
with col2:
    st.metric("平均分數", 78.5)
with col3:
    st.metric("最高分", 95)

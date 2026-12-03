
import streamlit as st

st.title("➕ Simple Plus Calculator")

num1 = st.number_input("First Number", value=0.0)
num2 = st.number_input("Second Number", value=0.0)

if st.button("Add"):
    result = num1 + num2
    st.success(f"Answer: {result}")

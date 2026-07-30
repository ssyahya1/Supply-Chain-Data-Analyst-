import streamlit as st
from database import load_data

df = load_data()

st.title("Raw Product Data")

st.dataframe(
    df,
    use_container_width=True
)
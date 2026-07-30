import streamlit as st
import plotly.express as px
from database import load_data

df = load_data()

st.title("Price Analysis")

fig = px.histogram(
    df,
    x="Price",
    title="Price Distribution"
)

st.plotly_chart(fig)
import streamlit as st
import plotly.express as px
from database import load_data

df = load_data()

st.title("Inventory Analysis")

stock = (
    df.groupby("Product_type")["Stock levels"]
    .sum()
    .reset_index()
)

fig = px.bar(
    stock,
    x="Product_type",
    y="Stock levels",
    title="Stock by Product Type"
)

st.plotly_chart(fig)
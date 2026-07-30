import streamlit as st
import plotly.express as px
from database import load_data

df = load_data()

st.title("Product Analysis")

product_count = (
    df["Product_type"]
    .value_counts()
    .reset_index()
)

product_count.columns = [
    "Product Type",
    "Count"
]

fig = px.bar(
    product_count,
    x="Product Type",
    y="Count",
    title="Products by Type"
)

st.plotly_chart(fig)
import streamlit as st
import pandas as pd
import mysql.connector
import plotly.express as px
from database import load_data

df = load_data()


st.sidebar.title("Supply Chain Dashboard")

st.sidebar.write(
    "Analyze products, inventory, sales, suppliers and shipping performance."
)



st.title("📦 Supply Chain Analytics Dashboard")

st.markdown(
    """
    This dashboard provides insights into:
    - Product performance
    - Inventory levels
    - Revenue analysis
    - Shipping efficiency
    - Supplier performance
    """
)



col1, col2, col3, col4 = st.columns(4)


with col1:
    st.metric(
        "Total Products",
        len(df)
    )


with col2:
    st.metric(
        "Average Price",
        f"£{df['Price'].mean():.2f}"
    )


with col3:
    st.metric(
        "Total Stock",
        int(df["Stock levels"].sum())
    )


with col4:
    st.metric(
        "Average Availability",
        f"{df['Availability'].mean():.1f}%"
    )



st.subheader("Products by Type")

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
    title="Product Distribution"
)


st.plotly_chart(
    fig,
    use_container_width=True
)



st.subheader("Raw Data")

st.dataframe(
    df,
    use_container_width=True
)
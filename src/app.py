"""
Streamlit app for visualizing tips in a restaurant.
"""

import streamlit as st

from src.data import load_data

st.title("Чаевые в ресторане: сумма счёта vs чаевые")

df = load_data()

st.scatter_chart(df, x="total_bill", y="tip", color="smoker")

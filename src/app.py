"""
Streamlit app for visualizing tips in a restaurant.
"""

import streamlit as st

from src.data import load_data

st.title("Чаевые в ресторане: сумма счёта vs чаевые")
st.write("Это приложение для визуализации данных о чаевых в ресторане.")

df = load_data()

st.scatter_chart(df, x="total_bill", y="tip", color="smoker")

st.write(df.head())

st.write(df.tail())

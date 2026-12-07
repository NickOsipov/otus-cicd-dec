import pandas as pd
import streamlit as st

st.title("Чаевые в ресторане: сумма счёта vs чаевые")

df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv")

st.scatter_chart(df, x="total_bill", y="tip", color="smoker")

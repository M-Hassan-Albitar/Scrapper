import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("data.txt")
st.title("Temperature Webpage")

figure = px.line(df, x="Date", y="Temperature", title="Temperature", width=800, height=400)
figure.show()
st.plotly_chart(figure)

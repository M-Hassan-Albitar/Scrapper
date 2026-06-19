import streamlit as st
# import pandas as pd
import plotly.express as px
import sqlite3

# df = pd.read_csv("data.txt")
connection = sqlite3.connect('data.db')
cursor = connection.cursor()
db_data = cursor.execute('SELECT * FROM temperature')
rows = db_data.fetchall()

new_rows = [{"Date": row[0], "Temperature": row[1]} for row in rows]
# print(new_rows)
st.title("Temperature Webpage")

figure = px.line(new_rows, x="Date", y="Temperature", title="Temperature", width=800, height=400)
# figure.show()
st.plotly_chart(figure)

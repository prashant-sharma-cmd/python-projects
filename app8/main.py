import streamlit as st
import plotly.express as px
from backend import sentiment_analysis as sa

st.title("Diary Tone")
st.header("Positivity")
data1 = sa("positive")
pos_fig = px.line(x=data1.keys(), y=data1.values(),
                 labels={"x": "Date", "y": "Positivity"})
st.plotly_chart(pos_fig)


st.header("Negativity")
data2 = sa("negative")
neg_fig = px.line(x=data2.keys(), y=data2.values(),
                 labels={"x": "Date", "y": "Negativity"})
st.plotly_chart(neg_fig)

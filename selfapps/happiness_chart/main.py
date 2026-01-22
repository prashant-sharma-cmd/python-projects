import streamlit as st
import plotly.express as px
from get_data import get_data

st.title("In Search for Happiness")

data1 = st.selectbox("Select the data for the X-axis",
                     ["GDP", "Happiness", "Generosity"])
data2 = st.selectbox("Select the data for the Y-axis",
                     ["GDP", "Happiness", "Generosity"])

d1, d2 = get_data(data1, data2)

st.subheader(f"{data1} and {data2}")

figure = px.scatter(x=d1, y=d2, labels={"x": f"{data1}", "y": f"{data2}"})
st.plotly_chart(figure)

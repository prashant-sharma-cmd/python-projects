import streamlit as st
import plotly.express as px
from backend import get_data

# Add title, text input, slider, select-box and sub-header
st.title("Weather Forecast for the Next Days")
place = st.text_input("Place: ")
days = st.slider("Forecast Days", min_value=1, max_value=5, step=1,
                 help="Select the number of days you want forecast")
option = st.selectbox("Select data to view",
                    ("Temperature", "Sky"))

st.subheader(f"{option} for the next {days} days in {place}")

if place:
    try:
        data = get_data(place, days)

        if option == "Temperature":
            temperature = [item["main"]["temp"] for item in data]
            temperature = [item/10 for item in temperature]
            date = [item["dt_txt"] for item in data]
            # Create a temperature plot
            figure = px.line(x=date, y=temperature,
                             labels={"x": "Date", "y": "Temperature (C)"})
            st.plotly_chart(figure)

        if option == "Sky":
            images = {
                "Clear": "images/clear.png", "Clouds": "images/cloud.png",
                "Rain": "images/rain.png", "Snow": "images/snow.png",
            }
            sky_condition = [item["weather"][0]["main"] for item in data]
            paths = [images[condition] for condition in sky_condition]
            date = [item["dt_txt"] for item in data]
            st.image(paths, width=100)
    except KeyError:
        st.warning('Please enter a valid location', icon="⚠️")


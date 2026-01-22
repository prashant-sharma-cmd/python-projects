import requests
import pandas as pd
API_KEY = '141710af2113bab9f55ef73e1bcd33d5'

def get_data(place, forecast_days):
    url = (f"http://api.openweathermap.org/data/2.5/forecast?q={place}&"
           f"appid={API_KEY}")
    response = requests.get(url)
    data = response.json()
    filtered_data = data["list"]
    no_of_values = 8*forecast_days
    filtered_data = filtered_data[:no_of_values]
    return filtered_data

if __name__ == "__main__":
    print(get_data(place="Tokyo", forecast_days=2))
import requests
from django.conf import settings


class OpenWeatherClient:
    GEO_URL = "http://api.openweathermap.org/geo/1.0/direct"
    CURRENT_URL = "https://api.openweathermap.org/data/2.5/weather"
    FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

    def __init__(self):
        self.api_key = settings.WEATHER_API_KEY

    def get_coordinates(self, city_name:str, limit: int=1):
        response = requests.get(
            self.GEO_URL,
            params={
                "q":city_name,
                "limit":limit,
                "appid":self.api_key,
            },
            timeout=10
        )
        response.raise_for_status()
        data = response.json()

        if not data:
            raise ValueError(f"City '{city_name}' not found in OpenWeather")

        return data[0]

    def get_current_weather(self, lat:float, lon:float):
        response = requests.get(
            self.CURRENT_URL,
            params={
                "lat":lat,
                "lon":lon,
                "appid": self.api_key,
                "units": "metric",
            },
            timeout=10

        )
        response.raise_for_status()
        return response.json()

    def get_forecast(self, lat:float, lon:float):
        response = requests.get(
            self.FORECAST_URL,
            params={
                "lat": lat,
                "lon": lon,
                "appid": self.api_key,
                "units": "metric",
            },
            timeout=10
        )
        response.raise_for_status()
        return response.json()




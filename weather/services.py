from django.utils import timezone

from locations.models import City
from weather.models import WeatherSnapshot
from weather.clients import OpenWeatherClient


class WeatherService:
    def __init__(self):
        self.client = OpenWeatherClient()

    def fetch_and_store_current_weather(self, city_name:str) -> WeatherSnapshot:
        geo_data = self.client.get_coordinates(city_name=city_name)

        city, _ = City.objects.get_or_create(
            name = geo_data["name"],
            country_code = geo_data.get("country", ""),
            defaults = {
                "latitude": geo_data["lat"],
                "longitude": geo_data["lon"],
                "timezone": "",
            }
        )

        weather_data = self.client.get_current_weather(
            lat=city.longitude,
            lon=city.longitude,
        )

        snapshot = WeatherSnapshot.objects.create(
            city=city,
            weather_type=weather_data["weather"][0]["main"],
            current_temp=weather_data["main"]["temp"],
            feeling_temp=weather_data["main"].get("feels_like"),
            observed_at=timezone.now(),
        )

        return snapshot

    def get_daily_forecast(self, city_name:str):
        geo_data = self.client.get_coordinates(city_name=city_name)

        forecast_data = self.client.get_forecast(
            lat=geo_data["lat"],
            lon=geo_data["lon"]
        )

        daily_forecast = {}

        for item in forecast_data["list"]:
            date_str = item["dt_txt"].split(" ")[0]

            temp_min = item["main"]["temp_min"]
            temp_max = item["main"]["temp_max"]
            weather_type = item["weather"][0]["main"]

            if date_str not in daily_forecast:
                daily_forecast[date_str] = {
                    "date": date_str,
                    "temp_min": temp_min,
                    "temp_max": temp_max,
                    "weather_type": weather_type,
                    "count":1
                }
            else:
                daily_forecast[date_str]["count"] += 1

                if temp_min < daily_forecast[date_str]["temp_min"]:
                    daily_forecast[date_str]["temp_min"] = temp_min

                if temp_max > daily_forecast[date_str]["temp_max"]:
                    daily_forecast[date_str]["temp_max"] = temp_max

        return list(daily_forecast.values())
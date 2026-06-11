from django.urls import path
from .views import WeatherByCityView, WeatherHistory, WeatherForecastView


urlpatterns = [
    path("weather/", WeatherByCityView.as_view()),
    path("weather/history/", WeatherHistory.as_view()),
    path("weather/forecast/", WeatherForecastView.as_view())
]
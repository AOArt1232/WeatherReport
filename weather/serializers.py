from rest_framework import serializers
from weather.models import WeatherSnapshot


class WeatherSnapshotSerializer(serializers.ModelSerializer):

    city = serializers.CharField(source="city.name")

    class Meta:
        model = WeatherSnapshot
        fields = [
            "city",
            "weather_type",
            "current_temp",
            "feeling_temp",
            "observed_at",
        ]


class DailyForecastSerializer(serializers.Serializer):
    date = serializers.CharField()
    temp_min = serializers.FloatField()
    temp_max = serializers.FloatField()
    weather_type = serializers.CharField()
    count = serializers.IntegerField()

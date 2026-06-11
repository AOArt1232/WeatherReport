from django.shortcuts import render
from django.utils import timezone

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from datetime import timedelta

from locations.models import City
from .serializers import DailyForecastSerializer
from .serializers import WeatherSnapshotSerializer
from .services import WeatherService
from .models import WeatherSnapshot

class WeatherByCityView(APIView):
    def get(self, request):
        city_name = request.query_params.get("city")

        if not city_name:
            return Response({"error":"City parameter is required."}, status=status.HTTP_400_BAD_REQUEST)


        # if last_snapshot.observed_at
        city = City.objects.filter(name=city_name).first()
        if not city:
            return Response({"error": "City not found."}, status=status.HTTP_404_NOT_FOUND)

        service = WeatherService()
        last_snapshot = WeatherSnapshot.objects.filter(city=city).order_by("-observed_at").first()

        if last_snapshot:
            age = timezone.now() - last_snapshot.observed_at
            # if age > timedelta(hours=1):
            #     return Response({"error": "Last snapshot is too old."}, status=status.HTTP_400_BAD_REQUEST)

            if age < timedelta(minutes=10):
                serializer = WeatherSnapshotSerializer(last_snapshot)
                return Response(serializer.data, status=status.HTTP_200_OK)

        snapshot = service.fetch_and_store_current_weather(city_name)
        serializer = WeatherSnapshotSerializer(snapshot)
        return Response(serializer.data, status=status.HTTP_200_OK)






class WeatherHistory(APIView):
    def get(self, request):
        city_name = request.query_params.get("city")

        if not city_name:
            return Response({"error":"City parameter is required."}, status=status.HTTP_400_BAD_REQUEST)

        city = City.objects.filter(name=city_name).first()
        if not city:
            return Response({"error": "City not found."}, status=status.HTTP_404_NOT_FOUND)

        snapshot_history = WeatherSnapshot.objects.filter(city=city)

        serializer = WeatherSnapshotSerializer(snapshot_history, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)


class WeatherForecastView(APIView):
    def get(self, request):
        city_name = request.query_params.get("city")

        if not city_name:
            return Response(
                {"error": "City parameter is required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        service = WeatherService()
        forecast_data = service.get_daily_forecast(city_name)

        serializer = DailyForecastSerializer(forecast_data, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)






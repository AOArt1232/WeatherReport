from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from locations.models import City
from weather.models import WeatherSnapshot


class Command(BaseCommand):
    help = "Seed initial cities and weather data"

    def handle(self, *args, **kwargs):

        cities_data = [
            {
                "name":"Kyiv",
                "country_code":"UA",
                "latitude":50.4501,
                "longitude":30.5234,
                "timezone":"Europe/Kyiv"
            },
            {
                "name":"Lviv",
                "country_code":"UA",
                "latitude":49.8397,
                "longitude":24.0297,
                "timezone":"Europe/Kyiv"
            },
        ]

        for city_data in cities_data:
            city, created = City.objects.get_or_create(
            name=city_data["name"],
            country_code=city_data["country_code"],
            defaults={
                "latitude": city_data["latitude"],
                "longitude": city_data["longitude"],
                "timezone": city_data["timezone"],
                }
            )
            for i in range(3):
                WeatherSnapshot.objects.create(
                    city= city,
                    weather_type="Sunny" if i % 2 == 0 else "Cloudy",
                    current_temp=20 + i,
                    feeling_temp=22 + i,
                    observed_at = timezone.now() - timedelta(hours=i * 3),
                )
        self.stdout.write(self.style.SUCCESS("Seed completed successfully!"))

from django.db import models
from locations.models import City


# Create your models here.
class WeatherSnapshot(models.Model):
    city = models.ForeignKey(
        City,
        on_delete=models.CASCADE,
        related_name="weather_snapshots"
    )

    weather_type = models.CharField(max_length=200)
    current_temp = models.FloatField()
    feeling_temp = models.FloatField()
    observed_at = models.DateTimeField()

    def __str__(self):
        return f"{self.city.name} {self.observed_at}"




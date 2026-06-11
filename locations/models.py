from django.db import models

# Create your models here.

class City(models.Model):
    name = models.CharField(max_length=200)
    country_code = models.CharField(max_length=10)
    latitude = models.FloatField()
    longitude = models.FloatField()
    timezone = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name}"

from django.contrib import admin
from .models import WeatherSnapshot


@admin.register(WeatherSnapshot)
class WeatherSnapshotAdmin(admin.ModelAdmin):
    list_display = ("city", "weather_type", "current_temp", "feeling_temp", "observed_at")
    search_fields = ("observed_at", "city__name")
    list_filter = ("city",)



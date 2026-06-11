from django.contrib import admin
from .models import City


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "country_code", "latitude", "longitude")
    search_fields = ("name", "country_code")

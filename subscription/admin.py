from django.contrib import admin
from .models import Subscription


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ("id", "email", "city", "frequency", "is_active", "created_at")
    list_filter = ("id", "created_at")
    search_fields = ("email", "city")

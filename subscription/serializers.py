from rest_framework import serializers
from .models import Subscription


class SubscriptionSerializer(serializers.ModelSerializer):

    city_name = serializers.CharField(source="city.name", read_only=True)

    class Meta:
        model = Subscription
        fields = [
            "id",
            "city",
            "city_name",
            "email",
            "frequency",
            "is_active",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "city_name",
            "is_active",
            "created_at",
        ]

    def validate(self, data):
        email = data.get("email")
        city = data.get("city")

        if Subscription.objects.filter(email=email, city=city):
            raise serializers.ValidationError(
                "Subscription already exists for this email and city."
            )

        return data


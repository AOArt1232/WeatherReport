from subscription.models import Subscription
from weather.services import WeatherService
from django.core.mail import send_mail
from django.conf import settings


def send_weather_email(subscription:Subscription, snapshot):
    city_name = subscription.city.name

    subject = f"Weather Report for {city_name}"
    message = (
        f"Hello!\n\n"
        f"Here is your weather report for {city_name}:\n\n"
        f"Weather: {snapshot.weather_type}\n"
        f"Temperature: {snapshot.current_temp}\n"
        f"Feels like: {snapshot.feeling_temp}\n"
        f"Observed at: {snapshot.observed_at}\n\n"
        f"Thank you for using Weather Report."
    )

    send_mail(
        subject=subject,
        message=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[subscription.email]
    )

def get_active_subscriptions():
    return Subscription.objects.filter(is_active=True).select_related('city')

def send_weather_to_active_subscriptions():
    active_subscriptions = get_active_subscriptions()
    num_of_subscriptions = 0

    weather_client = WeatherService()
    weather_cache = {}

    for subscription in active_subscriptions:
        city_name = subscription.city.name

        if city_name not in weather_cache:
            snapshot = weather_client.fetch_and_store_current_weather(subscription.city_name)
            weather_cache[subscription.city_name] = snapshot
        else:
            snapshot = weather_cache[subscription.city_name]

        send_weather_email(subscription, snapshot)
        num_of_subscriptions += 1

    return num_of_subscriptions





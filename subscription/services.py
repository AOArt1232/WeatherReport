from .models import Subscription


def get_active_subscriptions():
    subscriptions = Subscription.objects.filter(is_active=True).order_by("-id")
    return subscriptions

def get_active_subscriptions_by_city(city):
    subscriptions = Subscription.objects.filter(is_active=True, city=city).order_by("-id")
    return subscriptions
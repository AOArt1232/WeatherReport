from django.urls import path
from .views import SubscriptionView, SubscriptionDetailView


urlpatterns = [
    path("subscriptions/", SubscriptionView.as_view()),
    path("subscriptions/<int:id>/", SubscriptionDetailView.as_view())
]
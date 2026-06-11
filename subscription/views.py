from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Subscription
from .serializers import SubscriptionSerializer

# Create your views here.

class SubscriptionView(APIView):
    def get(self, request):
        subscriptions = Subscription.objects.all().order_by("-pk")


        email = request.query_params.get("email")
        city = request.query_params.get("city")
        is_active = request.query_params.get("is_active")

        if email:
            subscriptions = subscriptions.filter(email=email)
        if city:
            subscriptions = subscriptions.filter(city=city)
        if is_active:
            subscriptions = subscriptions.filter(is_active=is_active)

        serializer = SubscriptionSerializer(subscriptions, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = SubscriptionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status.HTTP_201_CREATED)
        return Response(serializer.errors, status.HTTP_400_BAD_REQUEST)

class SubscriptionDetailView(APIView):

    def patch(self, request, id):
        subscription = Subscription.objects.filter(id=id).first()
        serializer = SubscriptionSerializer(subscription, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status.HTTP_200_OK)
        return Response(serializer.errors, status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        subscription = Subscription.objects.filter(id=id).first()
        if not subscription:
            return Response(status.HTTP_404_NOT_FOUND)
        subscription.delete()
        return Response(status.HTTP_204_NO_CONTENT)






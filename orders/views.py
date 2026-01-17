from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Order
from .serializer import OrderSerializer

class OrderListCreate(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer


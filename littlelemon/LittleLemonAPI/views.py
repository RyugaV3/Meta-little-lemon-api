from django.shortcuts import render
from .permissions import IsManager, IsDeliveryCrew, IsCustomer
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics, status 
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import NotFound

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Category, MenuItem, CartItem, Order, OrderItem
from .serializers import (
    CategorySerializer,
    MenuItemSerializer,
    CartItemSerializer,
    OrderSerializer,
    OrderItemSerializer,
)

from django.contrib.auth.models import User, Group

# Create your views here.

# 1. CategoryView
class CategoryView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


# 2. MenuItemView
class MenuItemView(generics.ListCreateAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer

    filterset_fields = ["category", "featured"]
    search_fields = ["title", "category__name"]
    ordering_fields = ["price", "title"]

    def get_permissions(self):
        if self.request.method in ["POST", "PUT", "PATCH", "DELETE"]:
            return [IsManager()]
        return [IsAuthenticated()]
    

# 3. MenuItemDetailView
class MenuItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer

    def get_permissions(self):
        if self.request.method in ["PUT", "PATCH", "DELETE"]:
            return [IsManager()]
        return [IsAuthenticated()]


# 4. Cart View
class CartView(generics.ListCreateAPIView):
    serializer_class = CartItemSerializer

    def get_queryset(self):
        return CartItem.objects.filter(user = self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user = self.request.user)


# 5. Cart Delete
class CartClearView(APIView):
    def delete(self, request):
        CartItem.objects.filter(user = request.user).delete()
        return Response(status = status.HTTP_200_OK)
    

# 6. Order View 
class OrderView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer

    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ["status", "delivery_crew"]
    ordering_fields = ["total", "id"]

    def get_queryset(self):
        user = self.request.user

        if user.groups.filter(name="Manager").exists():
            return Order.objects.all()
        
        if user.groups.filter(name="Delivery Crew").exists():
            return Order.objects.filter(delivery_crew=user)
        
        return Order.objects.filter(user=user)

    def create(self, request, *args, **kwargs):
        user = request.user
        cart_items = CartItem.objects.filter(user = user)

        if not cart_items:
            return Response({"message": "Cart is empty"}, status=400)
        
        order = Order.objects.create(user = user, total = 0)
        total = 0

        for item in cart_items:
            OrderItem.objects.create(
                order = order,
                menu_item = item.menu_item,
                quantity = item.quantity,
                price = item.menu_item.price
            )
            total += item.menu_item.price * item.quantity

        order.total = total
        order.save()

        cart_items.delete()

        return Response(OrderSerializer(order).data, status=201)
    
    def get_permissions(self):
        if self.request.method == "POST":
            return [IsCustomer()]
        return [IsAuthenticated()]


# 8. OrderDetailView
class OrderDetailView(generics.RetrieveUpdateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    def get_permissions(self):
        if self.request.method == "PATCH":
            return [IsAuthenticated()]
        return [IsAuthenticated()]
    

# User Management
class ManagerView(APIView):
    def post(self, request):
        user_id = request.data.get("user_id")

        if not user_id:
            return Response({"error": "user_id required"}, status=400)
        
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({"error": "User not found"}, status=404)
        
        group = Group.objects.get(name="Manager")
        group.user_set.add(user)

        return Response({"message": "user added to manager"})
    
class DeliveryCrewView(APIView):
    def post(self, request):
        user_id = request.data.get("user_id")

        if not user_id:
            return Response({"error": "user_id required"}, status=400)
        
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({"error": "User not found"}, status=404)
        
        group = Group.objects.get(name="Delivery Crew")
        group.user_set.add(user)
        
        return Response({"message": "user added to delivery crew"})
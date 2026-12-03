from django.urls import path
from .views import (
    CategoryView,
    MenuItemView,
    MenuItemDetailView,
    CartView,
    CartClearView,
    OrderView,
    OrderDetailView,
    ManagerView,
    DeliveryCrewView,
)

urlpatterns = [
    path('categories/', CategoryView.as_view()),

    path('menu-items/', MenuItemView.as_view()),
    path('menu-items/<int:pk>/', MenuItemDetailView.as_view()),
    
    path('cart/menu-items/', CartView.as_view()),
    path('cart/clear/', CartClearView.as_view()),

    path('orders/', OrderView.as_view()),
    path('orders/<int:pk>/', OrderDetailView.as_view()),

    path('groups/manager/users/', ManagerView.as_view()),
    path('groups/delivery-crew/users/', DeliveryCrewView.as_view()),
]
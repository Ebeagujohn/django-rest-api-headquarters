from django.urls import path
from . import views

urlpatterns = [
    path('items/', views.api_item_list, name='api_item_list'),
    path('items/create/', views.api_item_create, name='api_item_create'),
    path('items/<int:pk>/',views.api_item_detail, name='api_item_detail')
]

from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.search_drink, name='search_drink'),
    path('drink/<int:id>/', views.drink_details, name='drink_details')
]
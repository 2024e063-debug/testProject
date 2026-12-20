from django.urls import path
from . import views

urlpatterns = [
    path('', views.weather, name='weather'),
    path('pokemon/', views.pokemon, name='pokemon'),
]
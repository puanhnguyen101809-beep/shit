from django.urls import path
from rest_framework import routers
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('truong/', views.truong, name='truong'),
]

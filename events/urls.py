from django.urls import path
from . import views

urlpatterns = [
    path('', views.register_participant, name='register'),
    path('participants/', views.participants_list, name='participants_list'),
]
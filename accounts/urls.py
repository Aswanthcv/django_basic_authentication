from django.urls import path
from . import views

urlpatterns = [
    path('',views.register, name='register'),
    path('index/',views.index),
    path('profile/',views.profile),
    path('login/',views.login),
]
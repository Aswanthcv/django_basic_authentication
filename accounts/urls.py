from django.urls import path
from . import views

urlpatterns = [
    path('',views.register, name='register'),
    path('home/',views.home, name='home'),
    path('index/',views.index),
    path('profile/',views.profile),
    path('login/',views.login_view, name='login'),
    path('logout/',views.logout_view,name='logout'),
]
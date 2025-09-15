from django.urls import path
from .import views

urlpatterns = [
    path('', views.home, name='home'),
    path('enter_otp/', views.enter_otp, name='enter_otp'),
    path('thank_you/', views.thank_you, name='thank_you'),
]
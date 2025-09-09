from django.urls import path
from . import views

urlpatterns = [
    path('today/', views.today, name='today'),
    path('square/<int:number>/', views.square, name='square'),
    path('lucky/', views.lucky_number, name='lucky_number'),
    path('go-home/', views.redirect_home_funfacts, name='redirect_home_funfacts'), 
]

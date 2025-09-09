from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('greet/<str:name>/', views.greet, name='greet'),
    path('number/<int:max>/', views.random_number, name='random_number'),
    path('start/', views.redirect_home, name='redirect_home'),
]

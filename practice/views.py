from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse
import random

def home(request):
    return HttpResponse("<h1>Welcome to the Practice App!</h1>")

def greet(request, name):
    return HttpResponse(f"<h1>Hello, {name.title()}!</h1>")

def random_number(request, max):
    number = random.randint(1, max)
    return HttpResponse(f"<h1>Your random number between 1 and {max}: {number}</h1>")

def redirect_home(request):
    return HttpResponseRedirect(reverse('home'))


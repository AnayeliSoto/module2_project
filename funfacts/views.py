from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse
import random
from datetime import date

def today(request):
    today_date = date.today().strftime("%B %d, %Y")
    return HttpResponse(f"<h1>Today's Date: {today_date}</h1>")

def square(request, number):
    return HttpResponse(f"<h1>{number} squared is {number ** 2}</h1>")

def lucky_number(request):
    number = random.randint(1, 100)
    return HttpResponse(f"<h1>Your lucky number is: {number}</h1>")

def redirect_home_funfacts(request):
    return HttpResponseRedirect(reverse('home'))  


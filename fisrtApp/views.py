from django.shortcuts import render
from django.http import HttpResponse
import datetime
# Create your views here.
def display(request):
    return HttpResponse("Hello, welcome to First Django App!")

def current_Datetime(request):
    now = datetime.datetime.now()
    html = f"<html><body><h1>Current date and time is: {now}</h1></body></html>"
    return HttpResponse(html)
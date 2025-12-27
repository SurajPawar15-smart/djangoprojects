from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def displayQuote(request):
    quotes ="The best way to get started is to quit talking and begin doing. - Walt Disney";
    return HttpResponse(quotes)
    
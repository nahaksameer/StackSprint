from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def captain(request):
    return HttpResponse('<h1>hardik pandia is captain of mi</h2>')

def vc(request):
    return HttpResponse('<h1> vice caption of mumbai</h1>')
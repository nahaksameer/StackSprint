from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def captain(request):
    return HttpResponse('<h1>captain of rcb</h1>')
def vc(request):
    return HttpResponse('<h1> vice captain of rcb</h1>')
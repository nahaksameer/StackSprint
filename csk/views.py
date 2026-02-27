from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def captain(request):
    return HttpResponse('<h1><marquee>MS dhoni is cptain of csk</marquee></h1>')

def vc(request):
    return HttpResponse('<h1> vice caption is suresh raina</h1>')
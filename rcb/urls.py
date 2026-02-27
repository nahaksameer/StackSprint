from django.urls import path
from rcb.views import *
app_name = 'ramedh' 
urlpatterns = [
    path('captain/',captain,name='captain'),
    path('vc/',vc,name='vc'),
]
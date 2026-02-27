from django.urls import path
from mi.views import *
app_name='somthing'
urlpatterns = [
    path('captain/',captain,name='captain'),
    path('vc/',vc,name='vc'),
]
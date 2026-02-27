from django.urls import path
from csk.views import *
app_name='anithings'
urlpatterns = [
    path('captain/',captain,name='captain'),
    path('vc/',vc,name='vc'),
]
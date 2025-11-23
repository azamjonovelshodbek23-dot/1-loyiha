from django.urls import path
from .views import *

urlpatterns =[
    path('', home, name="home"),
    path('mashina/<int:pk>/', mashina, name="mashina"),
    path('mashina_qoshish/', mashina_qoshish, name="mashina_qoshish"),
]
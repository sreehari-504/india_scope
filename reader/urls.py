from django.urls import path
from . import views

urlpatterns = [
    path('',views.homepage, name='homepage'),
    path('read/', views.read_news, name='read-news'),
]
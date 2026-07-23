

from django.urls import path , include
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('homepage/', views.homepage, name="homepage"),
    path('link/', views.link, name="link"),
    path('shaqib/', views.shaqib, name="shaqib")
]

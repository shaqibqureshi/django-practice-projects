

from django.urls import path , include
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('homepage/', views.homepage, name="homepage"),
    path("delete/<int:Todo_id>/", views.delete_Todo, name="delete_Todo"),
    path("edit_Todo/<int:Todo_id>/", views.edit_Todo, name="edit_Todo"),
    path("Paid/<int:Todo_id>/", views.Paid, name="Paid"),
    path("Not_Paid/<int:Todo_id>/", views.Not_Paid, name="Not_Paid"),
    path('link/', views.link, name="link"),
    path('shaqib/', views.shaqib, name="shaqib")
]

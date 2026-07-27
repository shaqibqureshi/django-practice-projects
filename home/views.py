from django.shortcuts import render
from django.http import HttpResponse
from .models import Todo

# Create your views here.
def home(request):

    return render(request,"home.html", {})


def homepage(request):

    return render(request,"homePage.html", {})


def link(request):

    todos = Todo.objects.all()

    return render(request,"link.html", {

        "page" : link,
        "todos" : todos,
    })

def shaqib(request):

    return render(request,"shaqib.html", {})
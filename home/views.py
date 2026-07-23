from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.
def home(request):

    return render(request,"home.html", {})


def homepage(request):

    return render(request,"homePage.html", {})


def link(request):

    

    return render(request,"link.html", {})

def shaqib(request):

    return render(request,"shaqib.html", {})
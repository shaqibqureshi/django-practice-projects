from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.contrib.auth.forms import UserCreationForm
# Create your views here.


def registration(request):

    

    if request.method =="POST":
        user_registration =UserCreationForm(request.POST)
        if user_registration.is_valid():
            user_registration.save()
            return redirect("link")

    else:
    
        user_registration =UserCreationForm()


    return render(request,"register.html",{
        'user_registration' : user_registration
    })


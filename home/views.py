from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Todo, Todo
from .forms import TodoForm

# Create your views here.
def home(request):

    return render(request,"home.html", {})


def homepage(request):

    return render(request,"homePage.html", {})

def link(request):

    if request.method == "POST":
        form = TodoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("link")

    else:
        form = TodoForm()


    todos = Todo.objects.all()

    return render(request,"link.html", {

        "page" : link,
        "todos" : todos,
    })


def delete_Todo(request,Todo_id):

     todos =Todo.objects.get(id=Todo_id)
     todos.delete()
     return redirect("link")



def edit_Todo(request, Todo_id):

    todo = Todo.objects.get(id=Todo_id)

    if request.method == "POST":
        form = TodoForm(request.POST, instance=todo)

        if form.is_valid():
            form.save()
            return redirect("link")

    else:
        form = TodoForm(instance=todo)

    return render(request, "edit_Todo.html", {
        "form": form
    })








def shaqib(request):

    return render(request,"shaqib.html", {})
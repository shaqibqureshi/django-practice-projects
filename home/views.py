from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Todo
from .forms import TodoForm
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required

# Create your views here.
def home(request):

    return render(request,"home.html", {})


def homepage(request):

    return render(request,"homePage.html", {})


@login_required
def link(request):
   

    if request.method == "POST":
        form = TodoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("link")

    else:
        form = TodoForm()


    todos = Todo.objects.all()

    paginator = Paginator(todos, 3)


    page_number = request.GET.get("page")


    todos = paginator.get_page(page_number)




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


def Paid(request,Todo_id):

    Fees_Paid =Todo.objects.get(id=Todo_id)

    Fees_Paid.FEES = True 
    Fees_Paid.save()

    return redirect("link")


def Not_Paid(request,Todo_id):

    Fees_NotPaid = Todo.objects.get(id=Todo_id)

    Fees_NotPaid.FEES = False 

    Fees_NotPaid.save()

    return redirect("link")


def shaqib(request):

    return render(request,"shaqib.html", {})
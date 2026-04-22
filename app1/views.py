from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Todolist

# Create your views here
def home(request):
    people = [
        {
            "name": "Alice", "age": 30, "contact": "alice@example.com"
        },
        {
            "name": "Bob", "age": 25, "contact": "bob@example.com"
        },
        {
            "name": "Charlie", "age": 35, "contact": "charlie@example.com"
        }
    ]
    context = {
        "people": people,
        "heading": "user details",
        "title": "HomePage"
    }
    return render(request, 'home.html', context)

# About Us view


def index(request):
    return render(request, 'index.html')

def tasks(request):
    tasks = Todolist.objects.all()
    todo = tasks.all()
    total = todo.count()
    completed = tasks.filter(status=True).count()
    pending = tasks.filter(status=False).count()
    
    context = {
        "tasks": todo,
        "total": total,
        "completed": completed,
        "pending": pending
    }
    return render(request, 'tasks.html', context )

def create(request):
  if request.method == "POST":
     title = request.POST.get('title')
     description = request.POST.get('description')
     if title == '' or description == '':
         context = {
             'error' : "Both fields are required."
         }
         return render(request, 'create.html', context)
     Todolist.objects.create(name = title, description = description)
     return redirect('/tasks/')
  return render(request, 'create.html')

def mark(request, id ):
    task = Todolist.objects.get(id = id)
    task.status = True 
    task.save()
    return redirect('/tasks/')

def task_update(request, id):
    task = Todolist.objects.get(id=id)
    context = {
        "task": task
    }

    if request.method == "POST":
        title = request.POST.get('title')
        description = request.POST.get('description')

        if title == '' or description == '':
            context = {
                'error': "Both fields are required."
            }
            return render(request, 'create.html', context)

        task.title=title
        task.description = description
        task.save()
        return redirect('/tasks/')

    context = {
        "task": task
    }
    return render(request, 'edit.html', context)

def delete(request, id):
        task = Todolist.objects.get(id=id)
        task.delete()
        return redirect ('/tasks/')
    

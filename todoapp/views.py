from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from .models import Task
from .forms import TaskForm

# Create your views here.

def task_list(request):
    tasks = Task.objects.all().order_by('created_at')
    return render(request, 'todoapp/task_list.html', {'tasks': tasks})

def task_add(request):
    if request.method =='POST':
            form = TaskForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'todoapp/task_form.html', {'form':form})

def task_edit(request, id):
    task = get_object_or_404(Task, id=id)
    if request.method == 'POST':
            form = TaskForm(request.POST, instance=task)
            if form.is_valid():
                form.save()
                return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'todoapp/task_form.html', {'form':form})

def task_delete(request, id):
    task = get_object_or_404(Task, id=id)
    if request.method == 'POST':
            task.delete()
            return redirect('task_list')
    return render(request, 'todoapp/task_confirm_delete.html', {'task': task})

def task_toggle(request, id):
    task = get_object_or_404(Task, id=id)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'todoapp/register.html', {'form': form})
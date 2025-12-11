from django.http import HttpResponse
from django.shortcuts import render
from todo.models import Task

def home(request):
    tasks=Task.objects.filter(is_complete=False).order_by('-updated_at')
    completed_tasks=Task.objects.filter(is_complete=True) 
    context={
        'tasks':tasks,
        'complete':completed_tasks,
    }
    return render(request,'home.html',context)
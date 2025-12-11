from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import Task

def addTask(request):
    task=request.POST.get('task')
    if task:
         Task.objects.create(task=task)
    return redirect('home')

def mark_as_done(request,pk):
     task=get_object_or_404(Task,pk=pk)
     task.is_complete=True
     task.save()
     return redirect('home')

def mark_as_undone(request,pk):
     task=get_object_or_404(Task,pk=pk)
     task.is_complete=False
     task.save()
     return redirect('home')

def edit_task(request,pk):
     edit=get_object_or_404(Task,pk=pk)
     if request.method=='POST':
          new_task=request.POST['taski']
          edit.task=new_task
          edit.save()
          return redirect('home')
     else:
          context={
               'edit':edit,
          }
          return render(request,'edit_task.html',context)
     
def delete_task(request,pk):
     task=get_object_or_404(Task,pk=pk)
     task.delete()
     return redirect('home')

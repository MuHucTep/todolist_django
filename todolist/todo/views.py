from django.shortcuts import render, redirect
from django.http import HttpRequest, HttpResponse, HttpResponseNotFound
from . import models

def main_handler(request):
    tasks = models.Task.objects.all()

    return render(request, 'index.html', context={'tasks': tasks})

def page_not_found(request, exception):
    return HttpResponseNotFound(f'<h1>Что-то пошло не по плану...</h1>')

def delete_task_handler(request, task_id):
    tasks = models.Task.objects.filter(id=task_id).delete()
    return redirect('main_page')

def add_task_handler(request):
    title = request.POST.get('title')
    description = request.POST.get('description')
    models.Task.objects.create(
        title=title,
        description=description
    )

    return redirect('main_page')
from django.urls import path
from .views import *

urlpatterns = [
    path('', main_handler, name='main_page'),
    path('delete/<int:task_id>', delete_task_handler),
    path('add/', add_task_handler),
]

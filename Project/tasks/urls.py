from django.urls import path

from . import views

app_name = 'tasks'

urlpatterns = [
    path('', views.task_list, name='list'),
    path('tasks/add/', views.task_create, name='create'),
    path('tasks/<int:task_id>/edit/', views.task_update, name='update'),
    path('tasks/<int:task_id>/delete/', views.task_delete, name='delete'),
]

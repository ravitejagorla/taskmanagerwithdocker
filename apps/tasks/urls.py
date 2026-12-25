from django.urls import path
from .views import create_task, get_tasks, update_task, delete_task

urlpatterns = [
    path("create/", create_task, name="create_task"),
    path("", get_tasks, name="get_tasks"),
    path("<int:id>/update/", update_task, name="update_task"),
    path("<int:id>/delete/", delete_task, name="delete_task"),
]

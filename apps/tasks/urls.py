from django.urls import path
from .views import create_task, get_tasks, update_task, delete_task

urlpatterns = [
    path("create_task/", create_task, name="create_task/"),
    path("get_tasks/", get_tasks, name="get_tasks/"),
    path("update_task/<int:id>/", update_task, name="update_task"),
    path("delete_task/<int:id>/", delete_task, name="delete_task"),
]

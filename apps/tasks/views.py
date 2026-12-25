from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Task
from .serializer import TaskSerializer

@api_view(['POST'])
def create_task(request):
    try:
        data = request.data
        title = data.get('title') or ''
        description = data.get('description') or ''
        status = data.get('status') or 'pending'

        task = Task.objects.create(title=title, description=description, status=status)
        task_serializer = TaskSerializer(task)

        return Response({"success": True, "message": "Task created successfully", "data": task_serializer.data},status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({"error": True, "message": f"error{e}"},status=status.HTTP_400_BAD_REQUEST)
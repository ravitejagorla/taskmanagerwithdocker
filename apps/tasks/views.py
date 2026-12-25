from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Task
from .serializer import TaskSerializer

@api_view(['POST'])
def create_task(request):
    try:
        data = request.data
        print("=======================================")
        print("data", data)
        print("========================================")
        title = data.get('title') or ''
        description = data.get('description') or ''
        task_status = data.get('status') or 'pending'

        task = Task.objects.create(title=title, description=description, status=task_status)
        task_serializer = TaskSerializer(task)

        return Response({"success": True, "message": "Task created successfully", "data": task_serializer.data},status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({"error": True, "message": f"error{e}"},status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_tasks(request):
    try:
        tasks = Task.objects.all()
        task_serializer = TaskSerializer(tasks, many=True)
        return Response({"success": True, "message": "Task get successfully", "data": task_serializer.data},status=status.HTTP_201_CREATED)

    except Exception as e:
        return Response({"error": True, "message": f"error{e}"},status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
def update_task(request, id):
    try:
        data = request.data
        print("=======================================")
        print("data", data)
        print("========================================")
        title = data.get('title') or ''
        description = data.get('description') or ''
        task_status = data.get('status') or 'pending'

        task = Task.objects.get(id=id)
        task.title=title 
        task.description=description
        task.status=task_status
        task.save()
        task_serializer = TaskSerializer(task)
        return Response({"success": True, "message": "Task updated successfully", "data": task_serializer.data},status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({"error": True, "message": f"error{e}"},status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def delete_task(request, id):
    try:        
        task = Task.objects.get(id=id)
        task.delete()
        return Response({"success": True, "message": "Task delete successfully"},status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({"error": True, "message": f"error{e}"},status=status.HTTP_400_BAD_REQUEST)
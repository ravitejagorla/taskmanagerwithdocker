from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Task
from .serializer import TaskSerializer
import json
from redis.exceptions import RedisError
from .redis_client import redis_client

def clear_tasks_cache():
    try:
        redis_client.delete("tasks:list")
    except RedisError:
        pass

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
        clear_tasks_cache()
        task_serializer = TaskSerializer(task)

        return Response({"success": True, "message": "Task created successfully", "data": task_serializer.data},status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({"error": True, "message": f"error{e}"},status=status.HTTP_400_BAD_REQUEST)

# GET ALL TASKS
@api_view(['GET'])
def get_tasks(request):

    # 1. Try retrieving tasks from Redis
    try:
        cached_tasks = redis_client.get("tasks:list")
    except RedisError:
        cached_tasks = None

    # 2. If cache exists, return cached data
    if cached_tasks:
        return Response({ "success": True, "message": "Tasks retrieved from cache", "data": json.loads(cached_tasks)}, status=status.HTTP_200_OK)

    # 3. Cache miss: fetch tasks from database
    tasks = Task.objects.all()
    serializer = TaskSerializer(tasks, many=True)

    # 4. Store serialized data in Redis for 60 seconds
    try:
        redis_client.set(
            "tasks:list",
            json.dumps(serializer.data),
            ex=60
        )
    except RedisError:
        pass
    return Response({"success": True, "message": "Tasks retrieved from database", "data": serializer.data},status=status.HTTP_200_OK)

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
        clear_tasks_cache()
        task_serializer = TaskSerializer(task)
        return Response({"success": True, "message": "Task updated successfully", "data": task_serializer.data},status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({"error": True, "message": f"error{e}"},status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def delete_task(request, id):
    try:        
        task = Task.objects.get(id=id)
        task.delete()
        clear_tasks_cache()
        return Response({"success": True, "message": "Task delete successfully"},status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({"error": True, "message": f"error{e}"},status=status.HTTP_400_BAD_REQUEST)
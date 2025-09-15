from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from .serializer import TaskSerializer , UserSerializer
from rest_framework.response import Response
from rest_framework import status
from .models import Task
from drf_yasg.utils import swagger_auto_schema
from django.contrib.auth.models import User
# Create your views here.
class TaskListAPIView(APIView):
    def get(self , request):
        tasks = Task.objects.all()
        serializer  = TaskSerializer(tasks , many=True)
        return Response(serializer.data , status=status.HTTP_200_OK)
    
class TaskDetailAPIView(APIView):
    def get(self ,request , pk):
        task = get_object_or_404(Task , pk = pk)
        serializer = TaskSerializer(task)
        return Response(serializer.data , status=status.HTTP_200_OK)

class TaskCreateAPIView(APIView):
    @swagger_auto_schema(
    operation_description="Create a Task",
    request_body=TaskSerializer,
    responses={201: TaskSerializer},
    )
    def post(self , request ):
            serializer = TaskSerializer(data = request.data)
            if serializer.is_valid():
                 object = serializer.save()
                 return Response(TaskSerializer(object).data , status = status.HTTP_201_CREATED)
            return Response(serializer.errors , status= status.HTTP_400_BAD_REQUEST)
    

class TaskUpdateAPIView(APIView):
    @swagger_auto_schema(
    operation_description="update a task",
    request_body=TaskSerializer,
    responses={202: TaskSerializer},
    )
    def put(self , request , pk):
          task = get_object_or_404(Task, pk = pk)
          serializer = TaskSerializer(task , data = request.data)
          if serializer.is_valid():
               object = serializer.save()
               return Response(TaskSerializer(object).data  , status= status.HTTP_202_ACCEPTED)
          return Response(serializer.errors , status= status.HTTP_400_BAD_REQUEST)

class TaskDeleteAPIView(APIView):
     def delete(self , request , pk):
          task = get_object_or_404(Task , pk = pk)
          task.delete()
          return Response({'message':'Task is Delete'} , status=status.HTTP_200_OK)     


class MeAPIView(APIView):
     @swagger_auto_schema(operation_description="Data of superUser" , tags=["SuperUserData"])
     def get(self , request):
          # user  = User.objects.get(id = request.user.id)
          user = User.objects.all()
          serializer = UserSerializer(user , many = True)
          return Response(serializer.data)
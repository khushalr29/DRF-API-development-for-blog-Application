from rest_framework import serializers
from .models import Task
from django.contrib.auth.models import User

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id' ,'title' ,'due_date' , 'completed' ,'assigned_to']

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model =User  
        fields = "__all__"      
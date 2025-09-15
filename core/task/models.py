from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    title  = models.CharField(max_length=50)
    due_date = models.DateField()
    completed = models.BooleanField()
    assigned_to = models.ForeignKey(User , on_delete=models.SET_NULL , null= True , blank=True)
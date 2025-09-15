from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=300)

class Post(models.Model):
    title = models.CharField(max_length=300)
    content = models.TextField()
    img = models.ImageField(upload_to='posts/' ,blank=True  , null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(Category ,on_delete=models.SET_NULL , blank=True , null= True)
    author = models.ForeignKey(User, on_delete=models.SET_NULL , blank=True , null= True)
    
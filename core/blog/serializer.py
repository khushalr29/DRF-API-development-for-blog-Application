from rest_framework import serializers
from .models import Category , Post

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields= "__all__"

class PostSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only= True)
    category = serializers.PrimaryKeyRelatedField(queryset = Category.objects.all())
    class Meta:
        model = Post
        fields= ['id' , 'title' , 'content' , 'img' , 'created_at' , 'category' ,'author']
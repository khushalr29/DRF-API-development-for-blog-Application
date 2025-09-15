from rest_framework.views import APIView
from .models import Category , Post
from .serializer import CategorySerializer , PostSerializer
from rest_framework.response import Response
from rest_framework import status 
from django.shortcuts import get_object_or_404
from drf_yasg.utils import swagger_auto_schema


class CategoryListAPIView(APIView):
    def get(self , request):
        categories = Category.objects.all()
        serializer = CategorySerializer(categories , many = True)
        return Response(serializer.data)
    
class CategoryCreateAPIView(APIView):
    @swagger_auto_schema(
    operation_description="Create a category",
    request_body=CategorySerializer,
    responses={201: CategorySerializer},
    )    
    def post(self , request):
        serializer = CategorySerializer(data = request.data)
        if serializer.is_valid():
            object = serializer.save()
            return Response(CategorySerializer(object).data , status=status.HTTP_201_CREATED)
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)
    
class CategoryDetailAPIView(APIView):
    def get(self , request , pk):
        category = get_object_or_404(Category ,pk = pk )
        serializer = CategorySerializer(category)
        return Response(serializer.data , status= status.HTTP_200_OK)

class CategoryUpdateAPIView(APIView):
    @swagger_auto_schema(
    operation_description="Update a category",
    request_body=CategorySerializer,
    responses={200: CategorySerializer},
    )
    def put(self , request , pk):
        category = get_object_or_404(Category , pk = pk)
        serializer = CategorySerializer(category , data=request.data)
        if serializer.is_valid():
            object  = serializer.save()
            return Response(CategorySerializer(object).data , status=status.HTTP_200_OK)
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)

class CategoryDeleteAPIView(APIView):
    def delete(self  , request , pk):
        category  = get_object_or_404(Category , pk = pk)    
        category.delete()
        return Response({'message':'Blog is delete SuccessFully'} , status=status.HTTP_204_NO_CONTENT)

class BlogListAPIViews(APIView):
    def get(self , request):
        queryset = Post.objects.all()
        serializer= PostSerializer(queryset , many = True)
        return Response(serializer.data , status=status.HTTP_200_OK)
    
class BLogDetailAPIViews(APIView):
    def get (self , request , pk):
        post = get_object_or_404(Post , pk = pk)
        serializer  = PostSerializer(post)
        return Response(serializer.data , status= status.HTTP_200_OK)

class BlogCreateAPIViews(APIView):
    @swagger_auto_schema(
    operation_description="Create a Blog",
    request_body=PostSerializer,
    responses={201: PostSerializer},
    ) 
    def post(self , request):
        serializer = PostSerializer(data = request.data)
        if serializer.is_valid():
            object = serializer.save()
            return Response(PostSerializer(object).data , status= status.HTTP_201_CREATED) 
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)   

class BlogUpdateAPIViews(APIView):
    @swagger_auto_schema(
    operation_description="update a Blog",
    request_body=PostSerializer,
    responses={202: PostSerializer},
    )  
    def put(self  , request , pk):
        post  = get_object_or_404(Post , pk=pk)
        serializer= PostSerializer(post , data = request.data)
        if serializer.is_valid():
            object = serializer.save()
            return Response(PostSerializer(object).data  , status= status.HTTP_202_ACCEPTED)
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)
    
class BlogDeleteAPIViews(APIView):
    def delete(self , request , pk):
        post = get_object_or_404(Post , pk = pk )
        post.delete()
        return Response({'message': 'Post is Delete'} , status=status.HTTP_200_OK)
        

from django.urls import path
from .views import CategoryCreateAPIView ,CategoryListAPIView , CategoryDetailAPIView ,CategoryUpdateAPIView,CategoryDeleteAPIView , BlogListAPIViews ,BlogCreateAPIViews ,BLogDetailAPIViews ,BlogDeleteAPIViews ,BlogUpdateAPIViews

urlpatterns = [
    path('categories/' ,CategoryListAPIView.as_view() , name= 'Category-List'),
    path('categories/create/',CategoryCreateAPIView.as_view() , name= 'Category-Create'),
    path('categories/<int:pk>/' ,CategoryDetailAPIView.as_view() , name= 'Category-Detail'),
    path('categories/<int:pk>/update/' ,CategoryUpdateAPIView.as_view() , name= 'Category-Update'),
    path('categories/<int:pk>/delete/' ,CategoryDeleteAPIView.as_view() , name= 'Category-Delete'),
   
    path('blogs/' , BlogListAPIViews.as_view() , name= 'Blog-List'),
    path('blogs/create/' ,BlogCreateAPIViews.as_view() , name= 'Blog-Create'),
    path('blogs/<int:pk>/' ,BLogDetailAPIViews.as_view() , name= 'Blog-Detail'),
    path('blogs/<int:pk>/update/' ,BlogUpdateAPIViews.as_view() , name= 'Blog-Update'),
    path('blogs/<int:pk>/delete/' ,BlogDeleteAPIViews.as_view() , name= 'Blog-Delete'),


]
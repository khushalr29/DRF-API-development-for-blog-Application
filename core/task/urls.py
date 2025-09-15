from django.urls import path
from .views import TaskListAPIView , TaskCreateAPIView , TaskDetailAPIView , TaskDeleteAPIView ,TaskUpdateAPIView , MeAPIView


urlpatterns = [
    path('api/me' , MeAPIView.as_view() , name='LoginUser -Detail'),
    path('tasks/',TaskListAPIView.as_view() , name = 'task - List'),
    path('tasks/create/',TaskCreateAPIView.as_view() , name = 'task - Create'),
    path('tasks/<int:pk>/',TaskDetailAPIView.as_view() , name = 'task - Detail'),
    path('tasks/<int:pk>/update/',TaskUpdateAPIView.as_view() , name = 'task - Update'),
    path('tasks/<int:pk>/delete',TaskDeleteAPIView.as_view() , name = 'task - Delete'),            
]

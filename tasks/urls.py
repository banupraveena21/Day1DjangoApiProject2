from django.urls import path
from .views import TaskViewSet, TaskDetailView

urlpatterns = [

    path('', TaskViewSet.as_view(), name='Task_create'),
    path('task/<int:pk>/', TaskDetailView.as_view(), name='Task-detail'),

]
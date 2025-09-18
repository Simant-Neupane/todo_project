from django.urls import path
from . import views
urlpatterns = [
    path('tasks/', views.taskView),
    path('tasks/<int:pk>/', views.taskViewDetail),
]
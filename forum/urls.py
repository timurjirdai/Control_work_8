from django.urls import path
from .views import HomeView, TopicCreateView, TopicDetailView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('topic/create/', TopicCreateView.as_view(), name='topic_create'),
    path('topic/<int:pk>/', TopicDetailView.as_view(), name='topic_detail'),
]
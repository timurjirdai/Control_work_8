from django.urls import path
from .views import HomeView, TopicCreateView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('topic/create/', TopicCreateView.as_view(), name='topic_create'),
]
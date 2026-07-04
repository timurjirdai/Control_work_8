from django.urls import path
from .views import (HomeView,
                    ReplyDeleteView,
                    ReplyUpdateView,
                    TopicCreateView,
                    TopicDeleteView,
                    TopicDetailView,
                    TopicUpdateView)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('topic/create/', TopicCreateView.as_view(), name='topic_create'),
    path('topic/<int:pk>/', TopicDetailView.as_view(), name='topic_detail'),
    path('reply/<int:pk>/edit/', ReplyUpdateView.as_view(), name='reply_edit'),
    path('reply/<int:pk>/delete/', ReplyDeleteView.as_view(), name='reply_delete'),
    path('topic/<int:pk>/edit/', TopicUpdateView.as_view(), name='topic_edit'),
    path('topic/<int:pk>/delete/', TopicDeleteView.as_view(), name='topic_delete'),
]
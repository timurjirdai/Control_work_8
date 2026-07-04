from django.shortcuts import render
from django.views.generic import ListView, CreateView, DetailView
from .models import Topic
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy


class HomeView(ListView):
    model = Topic
    template_name = 'forum/home.html'
    context_object_name = 'topics'


class TopicCreateView(LoginRequiredMixin, CreateView):
    model = Topic
    fields = ['title', 'content']
    template_name = 'forum/topic_form.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    
class TopicDetailView(DetailView):
    model = Topic
    template_name = 'forum/topic_detail.html'
    context_object_name = 'topic'
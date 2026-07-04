from django.shortcuts import redirect
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from forum.forms import ReplyForm
from .models import Reply, Topic
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.core.paginator import Paginator


class HomeView(ListView):
    model = Topic
    template_name = 'forum/home.html'
    context_object_name = 'topics'
    paginate_by = 2

    def get_queryset(self):
        query = self.request.GET.get('q')
        queryset = Topic.objects.all()

        if query:
            queryset = queryset.filter(title__icontains=query)
            
        return queryset

class TopicCreateView(LoginRequiredMixin, CreateView):
    model = Topic
    fields = ['title', 'content']
    template_name = 'forum/topic_form.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    

class TopicDetailView(LoginRequiredMixin, DetailView):
    model = Topic
    template_name = 'forum/topic_detail.html'
    context_object_name = 'topic'
    

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        replies = self.object.replies.select_related('author')

        paginator = Paginator(replies, 5)

        page_number = self.request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        context['replies'] = page_obj
        context['page_obj'] = page_obj
        context['form'] = ReplyForm()

        context['user_topic_reply_count'] = replies.filter(
            author=self.request.user
        ).count() if self.request.user.is_authenticated else 0

        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

        if not request.user.is_authenticated:
            return redirect('login')

        form = ReplyForm(request.POST)

        if form.is_valid():
            reply = form.save(commit=False)
            reply.topic = self.object
            reply.author = request.user
            reply.save()

        return redirect('topic_detail', pk=self.object.pk)
    

class TopicUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Topic
    fields = ['title', 'content']
    template_name = 'forum/topic_form.html'

    def get_success_url(self):
        return self.object.get_absolute_url()

    def test_func(self):
        return self.get_object().author == self.request.user


class TopicDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Topic
    template_name = 'forum/topic_confirm_delete.html'
    success_url = reverse_lazy('home')

    def test_func(self):
        return self.get_object().author == self.request.user


class ReplyUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Reply
    fields = ['content']
    template_name = 'forum/reply_form.html'

    def get_success_url(self):
        return self.object.topic.get_absolute_url()

    def test_func(self):
        reply = self.get_object()
        return reply.author == self.request.user
    

class ReplyDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Reply
    template_name = 'forum/reply_confirm_delete.html'

    def get_success_url(self):
        return self.object.topic.get_absolute_url()

    def test_func(self):
        reply = self.get_object()
        return reply.author == self.request.user
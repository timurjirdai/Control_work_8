from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView
from accounts.models import User
from .forms import RegisterForm
from django.contrib.auth import login


class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response

class ProfileView(DetailView):
    model = User
    template_name = 'accounts/profile.html'
    context_object_name = 'profile_user'
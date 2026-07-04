from django.contrib.auth.mixins import UserPassesTestMixin
from .permissions import is_moderator


class ModeratorOrAuthorMixin(UserPassesTestMixin):
    def test_func(self):
        obj = self.get_object()
        user = self.request.user

        return user.is_authenticated and (
            is_moderator(user) or obj.author == user
        )
    
class ModeratorContextMixin:
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['is_moderator'] = is_moderator(self.request.user)
        return context
import secrets

from django.contrib.auth import login
from django.contrib.auth.mixins import  LoginRequiredMixin
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, ListView, DetailView, UpdateView

from config.settings import EMAIL_HOST_USER
from users.forms import UserRegisterForm, UserUpdateForm
from users.models import User


class UserCreateViews(CreateView):
    template_name = "users/user_form.html"
    form_class = UserRegisterForm
    success_url = reverse_lazy("users:login")


    def form_valid(self, form):
        user = form.save()
        user.is_active = False
        token = secrets.token_hex(16)
        user.token = token
        user.save()
        host = self.request.get_host()
        url = f'http://{host}/users/email-confirm/{token}/'

        send_mail(
            subject='Подтверждение почты',
            message=f'Здравствуйте, для регистрации почты {url} перейдите по ссылке',
            from_email=EMAIL_HOST_USER,
            recipient_list=[user.email],

        )

        return super().form_valid(form)

def email_verification(request, token):
    user = get_object_or_404(User, token=token)
    user.is_active = True
    user.save()
    return redirect(reverse('users:login'))

class UserListView(LoginRequiredMixin, ListView):

    model = User
    template_name = "users/users_list.html"

class UserDetailView(DetailView):
    model = User
    template_name = "users/user_detail.html"
    context_object_name = 'users'

class UserUpdateView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = UserUpdateForm
    template_name = "users/users_update.html"
    success_url = reverse_lazy("users:users_list")


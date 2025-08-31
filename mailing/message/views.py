from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView


from mailing.forms import MessageForm
from mailing.models import Message
from mailing.services import get_list_by_owner


class MessageListView(ListView):
    """Контроллер вывода списка сообщений"""
    model = Message
    template_name = "mailing/message/message_list.html"

    def get_queryset(self):
        if not self.request.user.has_perm("mailing.view_message"):
            return get_list_by_owner(self.request.user.id, Message)
        return Message.objects.all()

class MessageDetailView(LoginRequiredMixin, DetailView):
    """Контроллер детализации сообщения"""
    model = Message
    template_name = "mailing/message/message_detail.html"
    context_object_name = 'message'

class MessageCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    """Контроллер создания нового сообщения"""
    model = Message
    form_class = MessageForm
    template_name = "mailing/message/message_form.html"
    success_url = reverse_lazy("mailing:message_list")
    permission_required = "mailing.add_message"

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class MessageDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    """Контроллер удаления сообщения"""
    model = Message
    template_name = "mailing/message/message_delete.html"
    success_url = reverse_lazy("mailing:message_list")
    context_object_name = 'message'
    permission_required = "mailing.delete_message"


class MessageUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    """Контроллер изменения сообщения"""
    model = Message
    form_class = MessageForm
    template_name = "mailing/message/message_update.html"
    success_url = reverse_lazy("mailing:message_list")
    permission_required = "mailing.change_message"
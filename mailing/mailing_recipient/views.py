from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView


from mailing.forms import MailingRecipientForm
from mailing.models import MailingRecipient
from mailing.services import get_list_by_owner


class MailingRecipientListView(LoginRequiredMixin, ListView):
    """Контроллер вывода списка получателей рассылок"""
    model = MailingRecipient
    template_name = "mailing/recipient/recipient_list.html"

    def get_queryset(self):
        if not self.request.user.has_perm("mailing.view_mailingrecipient"):
            return get_list_by_owner(self.request.user.id, MailingRecipient)
        return MailingRecipient.objects.all()


class MailingRecipientDetailView(DetailView):
    """Контроллер детализации получателя рассылок"""
    model = MailingRecipient
    template_name = "mailing/recipient/recipient_detail.html"
    context_object_name = "mailing_recipient"

class MailingRecipientCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    """Контроллер создания получателя рассылок"""
    model = MailingRecipient
    form_class = MailingRecipientForm
    template_name = "mailing/recipient/recipient_form.html"
    success_url = reverse_lazy("mailing:mailing_list")
    permission_required = "mailing.add_mailingrecipient"

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class MailingRecipientDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    """Контроллер удаления получателя рассылок"""
    model = MailingRecipient
    template_name = "mailing/recipient/recipient_delete.html"
    success_url = reverse_lazy("mailing:mailing_list")
    context_object_name = "mailing_recipient"
    permission_required = "mailing.delete_mailingrecipient"


class MailingRecipientUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    """Контроллер изменения данных получателя рассылок"""
    model = MailingRecipient
    form_class = MailingRecipientForm
    template_name = "mailing/recipient/recipient_update.html"
    success_url = reverse_lazy("mailing:mailing_list")
    permission_required = "mailing.change_mailingrecipient"


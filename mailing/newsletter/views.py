from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib import messages


from mailing.forms import NewsletterForm
from mailing.models import Newsletter
from mailing.services import update_status, send_email, get_list_by_owner


class NewsletterListView(ListView):
    """Контроллер вывода списка рассылок"""
    model = Newsletter
    template_name = "mailing/newsletter/newsletter_list.html"

    def get_queryset(self):
        if not self.request.user.has_perm("mailing.view_newsletter"):
            return get_list_by_owner(self.request.user.id, Newsletter)
        return Newsletter.objects.all()

class NewsletterDetailView(LoginRequiredMixin, DetailView):
    """Контроллер детализации рассылки"""
    model = Newsletter
    template_name = "mailing/newsletter/newsletter_detail.html"
    context_object_name = "newsletter"

class NewsletterCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    """Контроллер создания новой рассылки"""
    model = Newsletter
    form_class = NewsletterForm
    template_name = "mailing/newsletter/newsletter_form.html"
    success_url = reverse_lazy("mailing:newsletter_list")
    permission_required = "mailing.add_newsletter"

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class NewsletterDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    """Контроллер удаления получателя рассылок"""
    model = Newsletter
    template_name = "mailing/newsletter/newsletter_delete.html"
    success_url = reverse_lazy("mailing:newsletter_list")
    context_object_name = "newsletter"
    permission_required = "mailing.delete_newsletter"


class NewsletterUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    """Контроллер изменения рассылки"""
    model = Newsletter
    form_class = NewsletterForm
    template_name = "mailing/newsletter/newsletter_update.html"
    success_url = reverse_lazy("mailing:newsletter_list")
    permission_required = "mailing.change_newsletter"

class NewsletterSendMail(LoginRequiredMixin, View):
    """Класс для отправки писем пользователям"""

    model = Newsletter
    template_name = "mailing/newsletter/newsletter_detail.html"
    context_object_name = "newsletters"

    def post(self, request, pk):
        newsletter = get_object_or_404(Newsletter, id=pk)
        if newsletter.status == "complete":
            messages.error(request, "Рассылка не может быть инициирована, так как была завершена")
        else:
            self.send_emails(newsletter, request)
            messages.success(request, "Письма отправлены!")

        return redirect("mailing:newsletter_detail", pk=pk)

    @staticmethod
    def send_emails(newsletter, request):
        recipients = [recipient.email for recipient in newsletter.recipients.all()]
        update_status(newsletter)
        if newsletter.status != "complete":
            for recipient in recipients:
                send_email(newsletter, recipient)
        else:
            messages.error(
                request, f"Рассылка не может быть инициирована, так как дата окончания рассылки {newsletter.end_time}"
            )


class DisableNewsletterView(LoginRequiredMixin, View):

    def post(self, request, pk):
        newsletter = get_object_or_404(Newsletter, id=pk)

        if not request.user.has_perm("mailing.can_disable_newsletter"):
            raise PermissionDenied("У вас нет права на отключение/включение рассылки")
        if newsletter.status == "complete":
            newsletter.status = "launch"
        else:
            newsletter.status = "complete"

        newsletter.save()

        return redirect("mailing:newsletter_detail", pk=pk)
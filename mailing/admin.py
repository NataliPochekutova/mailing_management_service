from django.contrib import admin
from mailing.models import MailingRecipient, Message, Newsletter, MailingAttempt


@admin.register(MailingRecipient)
class MailingRecipientAdmin(admin.ModelAdmin):
    list_display = ("email", "first_name", "last_name", "surname")
    list_filter = ("first_name",)
    search_fields = ("email","first_name","last_name","surname",)

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ("subject_letter",)
    list_filter = ("subject_letter",)
    search_fields = ("subject_letter",)

@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    list_display = ("name", "start_time", "end_time", "status",)
    list_filter = ("name", "start_time", "end_time", "status",)
    search_fields = ("name", "start_time", "end_time", "status",)

@admin.register(MailingAttempt)
class MailingAttempt(admin.ModelAdmin):
    list_display = ("create_at", "status", "mail_response", "newsletter")

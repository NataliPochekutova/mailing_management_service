from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from django.views.decorators.cache import cache_page

from mailing.apps import MailingConfig
from mailing.mailing_recipient.views import MailingRecipientListView, MailingRecipientDetailView, MailingRecipientCreateView, \
    MailingRecipientDeleteView, MailingRecipientUpdateView
from mailing.message.views import MessageListView, MessageDetailView, MessageCreateView, MessageDeleteView, MessageUpdateView
from mailing.newsletter.views import (NewsletterListView, NewsletterDetailView, NewsletterCreateView,
                                      NewsletterDeleteView, NewsletterUpdateView, NewsletterSendMail,
                                      DisableNewsletterView)
from mailing.statistics.views import MailingAttemptView
from mailing.views import HomeViews

app_name = MailingConfig.name




urlpatterns = [
    path("", HomeViews.as_view(), name="home"),
    path("attempt/", MailingAttemptView.as_view(), name="attempt"),

    path("recipient/recipient_list/", cache_page(60)(MailingRecipientListView.as_view()), name="recipient_list"),
    path("recipient/recipient_detail/<int:pk>/", MailingRecipientDetailView.as_view(), name="recipient_detail"),
    path("recipient/recipient_create/", MailingRecipientCreateView.as_view(), name="recipient_create"),
    path("recipient/recipient_delete/<int:pk>/", MailingRecipientDeleteView.as_view(), name="recipient_delete"),
    path("recipient/recipient_update/<int:pk>/", MailingRecipientUpdateView.as_view(), name="recipient_update"),

    path("message/message_list/", cache_page(60)(MessageListView.as_view()), name="message_list"),
    path("message/message_detail/<int:pk>/", MessageDetailView.as_view(), name="message_detail"),
    path("message/message_create/", MessageCreateView.as_view(), name="message_create"),
    path("message/message_delete/<int:pk>/", MessageDeleteView.as_view(), name="message_delete"),
    path("message/message_update/<int:pk>/", MessageUpdateView.as_view(), name="message_update"),

    path("newsletter/newsletter_list/", (NewsletterListView.as_view()), name="newsletter_list"),
    path("newsletter/newsletter_detail/<int:pk>/", NewsletterDetailView.as_view(), name="newsletter_detail"),
    path("newsletter/newsletter_create/", NewsletterCreateView.as_view(), name="newsletter_create"),
    path("newsletter/newsletter_delete/<int:pk>/", NewsletterDeleteView.as_view(), name="newsletter_delete"),
    path("newsletter/newsletter_update/<int:pk>/", NewsletterUpdateView.as_view(), name="newsletter_update"),
    path("newsletter/<int:pk>/sendmail", NewsletterSendMail.as_view(), name="newsletter_sendmail"),
    path("newsletter/<int:pk>/disable_newsletter", DisableNewsletterView.as_view(), name="disable_newsletter"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
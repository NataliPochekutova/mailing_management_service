from django.conf import settings
from django.contrib.auth.models import User
from django.core.validators import EmailValidator
from django.db import models

class MailingRecipient(models.Model):
    """Модель Получатель рассылок"""

    email = models.EmailField(
        unique=True, verbose_name="Email", help_text="Укажите вашу электронную почту", validators=[EmailValidator()]
    )
    first_name = models.CharField(max_length=100, verbose_name="Имя")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")
    surname = models.CharField(max_length=100, verbose_name="Отчество", null=True, blank=True)
    comment = models.TextField(verbose_name="Комментарий", null=True, blank=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="Создатель получателя рассылки",
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name} email: {self.email}"

    class Meta:
        verbose_name = "получатель"
        verbose_name_plural = "получатели"
        ordering = ["last_name", "first_name"]

class Message(models.Model):
    """Модель Сообщение"""

    subject_letter = models.CharField(max_length=300, verbose_name="Тема письма")
    body_letter = models.TextField(verbose_name="Тело письма", null=True, blank=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="Создатель сообщения",
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
    )


    def __str__(self):
        return f"{self.subject_letter}"

    class Meta:
        verbose_name = "сообщение"
        verbose_name_plural = "сообщения"
        ordering = ["subject_letter"]

class Newsletter(models.Model):
    """Модель Рассылка"""

    CREATED = "create"
    LAUNCHED = "launch"
    COMPLETED = "complete"

    STATUS_CHOICES = [
        (CREATED, "Создана"),
        (LAUNCHED, "Запущена"),
        (COMPLETED, "Завершена"),
    ]
    name = models.CharField(max_length=50, verbose_name="Название рассылки")
    start_time = models.DateTimeField(verbose_name="Дата и время создания первой отправки", null=True, blank=True)
    end_time = models.DateTimeField(verbose_name="Дата и время окончания отправки", null=True, blank=True)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default=CREATED, verbose_name="статус рассылки")
    message = models.ForeignKey(
        to=Message,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="newsletters",
        verbose_name="Сообщение",
    )
    recipients = models.ManyToManyField(
        to=MailingRecipient, related_name="newsletters", verbose_name="Получатели рассылки"
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="Создатель рассылки",
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
    )


    def __str__(self):
        return f"{self.name}: Дата первой рассылки: {self.start_time}, дата последней рассылки: {self.end_time}"

    class Meta:
        verbose_name = "рассылка"
        verbose_name_plural = "рассылки"
        ordering = ["name", "start_time", "end_time"]
        permissions = [
            ("can_disable_newsletter", "Can disable newsletter"),
        ]

class MailingAttempt(models.Model):
    """Модель Попытка рассылки"""

    SUCCESS = "success"
    FAILURE = "failure"

    STATUS_CHOICES = [
        (SUCCESS, "Успешно"),
        (FAILURE, "Не успешно"),
    ]
    create_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default=SUCCESS, verbose_name="Успешность рассылки"
    )
    mail_response = models.TextField(verbose_name="Ответ почтового сервера", null=True, blank=True)
    newsletter = models.ForeignKey(
        to=Newsletter,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="mailingattempts",
        verbose_name="Попытка рассылки",
    )
    email_recipient = models.EmailField(verbose_name="Email", null=True, blank=True)

    class Meta:
        verbose_name = "попытка рассылки"
        verbose_name_plural = "попытки рассылки"
        ordering = ["status"]

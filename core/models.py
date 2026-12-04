from django.db import models


class Ticket(models.Model):
    PRIORITY_CHOICES = [
        ("Обычный", "Обычный"),
        ("Высокий", "Высокий"),
        ("Критический", "Критический"),
    ]

    title = models.CharField(max_length=200, verbose_name="Тема заявки")
    description = models.TextField(blank=True, verbose_name="Описание")
    priority = models.CharField(
        max_length=50, default="Обычный", choices=PRIORITY_CHOICES,
        verbose_name="Приоритет",
    )
    status = models.CharField(max_length=50, default="Новая", verbose_name="Статус")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return self.title

    @property
    def priority_class(self):
        return {
            "Обычный": "badge-priority-normal",
            "Высокий": "badge-priority-high",
            "Критический": "badge-priority-critical",
        }.get(self.priority, "badge-priority-normal")

    @property
    def status_class(self):
        return {
            "Новая": "badge-status-new",
            "В работе": "badge-status-work",
            "Решена": "badge-status-done",
        }.get(self.status, "badge-status-new")


class Event(models.Model):
    """Событие системы — уведомление о действии с заявкой.

    Новая сущность версии 0.0.5: строка появляется при создании заявки
    и хранит, что произошло, с какой записью и когда.
    """

    KIND_TICKET_CREATED = "ticket_created"
    KIND_CHOICES = [
        (KIND_TICKET_CREATED, "Заявка создана"),
    ]

    STATUS_NEW = "новое"
    STATUS_READ = "прочитано"
    STATUS_CHOICES = [
        (STATUS_NEW, "новое"),
        (STATUS_READ, "прочитано"),
    ]

    kind = models.CharField(
        max_length=50, choices=KIND_CHOICES, default=KIND_TICKET_CREATED,
        verbose_name="Событие",
    )
    ticket = models.ForeignKey(
        Ticket, on_delete=models.CASCADE, related_name="events",
        verbose_name="Заявка",
    )
    message = models.CharField(max_length=255, verbose_name="Сообщение")
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW,
        verbose_name="Статус",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Когда")

    def __str__(self):
        return self.message

    @property
    def is_unread(self):
        return self.status == self.STATUS_NEW

    @property
    def status_class(self):
        return "badge-event-new" if self.is_unread else "badge-event-read"

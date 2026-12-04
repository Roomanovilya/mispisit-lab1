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

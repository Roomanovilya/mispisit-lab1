from django.db import models

class Ticket(models.Model):
    title = models.CharField(max_length=200, verbose_name="Тема заявки")
    description = models.TextField(blank=True, verbose_name="Описание")
    priority = models.CharField(max_length=50, default="Обычный", verbose_name="Приоритет")
    status = models.CharField(max_length=50, default="Новая", verbose_name="Статус")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return self.title

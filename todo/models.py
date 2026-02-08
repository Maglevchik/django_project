from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=200)  # Заголовок
    description = models.TextField()          # Описание
    completed = models.BooleanField(default=False)  # Статус выполнения
    created_at = models.DateTimeField(auto_now_add=True)  # Дата создания

    def __str__(self):
        return self.title
from django.db import models


class Todo(models.Model):
    title = models.CharField(
        max_length=155,
        verbose_name='Название'
    )
    description = models.TextField

    is_done = models.BooleanField(
        default = False
    )
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]
    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default='medium'
    )
    due_date = models.DateTimeField
    created_at = models.DateTimeField(
        auto_now_add = True
    )
    updated_at = models.DateTimeField(
        auto_now = True
    )
    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Лист'
        verbose_name_plural = 'Листы'

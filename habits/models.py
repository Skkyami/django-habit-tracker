from django.db import models
from django.conf import settings


class Habit(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name="Пользователь"
    )
    title = models.CharField(verbose_name="Название", max_length=200)
    description = models.TextField(verbose_name="Описание", blank=True)
    harm = models.BooleanField(verbose_name="Вред", default=False)
    frequency = models.IntegerField(verbose_name="Периодичность (в днях)")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return self.title


class HabitLog(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name="Пользователь"
    )
    habit = models.ForeignKey(
        Habit,
        on_delete=models.CASCADE,
        verbose_name="Привычка"
    )
    date = models.DateField(verbose_name="Дата выполнения")
    completed = models.BooleanField(verbose_name="Статус выполнения", default=False)

    def __str__(self):
        return f"{self.habit.title} - {self.date}"
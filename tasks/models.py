from django.db import models


class Task(models.Model):
    title = models.CharField(max_length=200, verbose_name='Заголовок задачи')
    description = models.TextField(verbose_name='Текст задачи')
    start_date = models.DateField(verbose_name='Дата начала')
    end_date = models.DateField(verbose_name='Дата завершения')
    
    def __str__(self):
        return self.title

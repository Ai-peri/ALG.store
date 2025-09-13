from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    age = models.PositiveIntegerField(blank=True, null=True,verbose_name='Возраст')
    phone = models.CharField(max_length=255, blank=True, null=True, verbose_name='Номер телефона')
    telegram = models.URLField(blank=True, null=True, verbose_name='Телеграм')


    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

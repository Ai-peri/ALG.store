from django.db import models
from django.contrib.auth.models import AbstractUser

class Product(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название")
    image = models.ImageField(verbose_name="Картинка")
    description = models.CharField(max_length=255, verbose_name="Описание")
    product_price = models.TextField(verbose_name="Цена")


    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты"
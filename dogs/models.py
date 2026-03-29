from django.db import models


class Breed(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name="Название породы",
        help_text="Введите название породы",
    )
    description = models.TextField(
        verbose_name="Описание", help_text="Укажите описание", blank=True, null=True
    )

    class Meta:
        verbose_name = "Порода"
        verbose_name_plural = "Породы"


class Dog(models.Model):
    name = models.CharField(
        max_length=100, verbose_name="Кличка собаки", help_text="Укажите кличку собаки"
    )
    breed = models.ForeignKey(
        Breed,
        on_delete=models.SET_NULL,
        verbose_name="Порода",
        help_text="Укажите породу",
        blank=True,
        null=True,
    )
    photo = models.ImageField(
        upload_to="dogs/photo",
        verbose_name="Фото собаки",
        help_text="Загрузите фото собаки",
        blank=True,
        null=True,
    )
    birthday = models.DateField(
        verbose_name="Дата рождения собаки",
        help_text="Укажите дату рождения собаки",
        blank=True,
        null=True,
    )

    class Meta:
        verbose_name = "Собака"
        verbose_name_plural = "Собаки"

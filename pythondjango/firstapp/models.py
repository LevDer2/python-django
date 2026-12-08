from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Restaurant(models.Model):
    address = models.CharField(
        'Адреса',
        max_length=255
    )

    michelin_stars = models.PositiveSmallIntegerField(
        'Кількість зірок Мішлен',
        default=0,
        validators=[MaxValueValidator(3)]
    )

    rating = models.DecimalField(
        'Рейтинг',
        max_digits=2,
        decimal_places=1,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(5)
        ]
    )

    cuisine = models.CharField(
        'Кулінарна традиція',
        max_length=100
    )

    def __str__(self):
        return self.address

    class Meta:
        verbose_name = 'Ресторан'
        verbose_name_plural = 'Ресторани'
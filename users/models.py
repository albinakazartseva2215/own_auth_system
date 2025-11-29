from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Модель User"""

    ADMIN = 'admin'
    USER = 'user'
    MANAGER = 'менеджер'
    GUEST = 'гость'

    STATUS_CHOICES = [
        (ADMIN, 'админ'),
        (USER, 'пользователь'),
        (MANAGER, 'менеджер'),
        (GUEST, 'гость'),
    ]

    username = None
    full_name = models.CharField(
        max_length=150,
        verbose_name='Фамилия, имя, отчество пользователя',
        blank=True,
        null=True,
        help_text='Введите фамилию, имя, отчество пользователя',
    )
    email = models.EmailField(unique=True, verbose_name='Email')
    role = models.CharField(
        max_length=12,
        choices=STATUS_CHOICES,
        default=GUEST,
        verbose_name='Роль пользователя',
    )
    image = models.ImageField(
        upload_to='avatars/',
        verbose_name='Аватарка',
        blank=True,
        null=True,
        help_text='Загрузите аватарку',
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return self.email

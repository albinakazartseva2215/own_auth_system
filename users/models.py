from django.contrib.auth.models import AbstractUser
from django.db import models

from business_elements.models import BusinessElement


class Role(models.Model):
    ROLE_CHOICES = [
        ('admin', 'Администратор'),
        ('manager', 'Менеджер'),
        ('user', 'Пользователь'),
        ('guest', 'Гость'),
    ]

    name = models.CharField(
        max_length=50,
        choices=ROLE_CHOICES,
        unique=True,
        verbose_name='Название роли'
    )
    description = models.TextField(
        blank=True,
        verbose_name='Описание роли'
    )
    permissions = models.JSONField(
        default=dict,
        blank=True,
        verbose_name='Права доступа'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активная роль'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )

    class Meta:
        verbose_name = 'Роль'
        verbose_name_plural = 'Роли'
        ordering = ['name']

    def __str__(self):
        return self.name


class User(AbstractUser):
    """Модель User"""

    username = None
    full_name = models.CharField(
        max_length=150,
        verbose_name='Фамилия, имя, отчество пользователя',
        blank=True,
        null=True,
        help_text='Введите фамилию, имя, отчество пользователя',
    )
    email = models.EmailField(unique=True, verbose_name='Email')
    role = models.ForeignKey(
        Role,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='users',
        verbose_name='Роль пользователя'
    )
    image = models.ImageField(
        upload_to='avatars/',
        verbose_name='Аватарка',
        blank=True,
        null=True,
        help_text='Загрузите аватарку',
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата регистрации'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return self.email


class AccessRolesRules(models.Model):
    """
    Модель для хранения правил доступа ролей к элементам приложения
    """
    role = models.ForeignKey(
        'Role',
        on_delete=models.CASCADE,
        related_name='access_rules',
        verbose_name='Роль'
    )
    element = models.ForeignKey(
        BusinessElement,
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name='access_rules',
        verbose_name='Элемент приложения'
    )
    read_permission = models.BooleanField(
        default=False,
        verbose_name='Чтение своих записей'
    )
    read_all_permission = models.BooleanField(
        default=False,
        verbose_name='Чтение всех записей'
    )
    create_permission = models.BooleanField(
        default=False,
        verbose_name='Создание записей'
    )
    update_permission = models.BooleanField(
        default=False,
        verbose_name='Редактирование своих записей'
    )
    update_all_permission = models.BooleanField(
        default=False,
        verbose_name='Редактирование всех записей'
    )
    delete_permission = models.BooleanField(
        default=False,
        verbose_name='Удаление своих записей'
    )
    delete_all_permission = models.BooleanField(
        default=False,
        verbose_name='Удаление всех записей'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )

    class Meta:
        verbose_name = 'Правило доступа роли'
        verbose_name_plural = 'Правила доступа ролей'
        unique_together = ['role', 'element']
        ordering = ['role', 'element']

    def __str__(self):
        return self.role.name

    @property
    def has_any_permission(self):
        """Проверка роли на хотя бы одно разрешение для business_element"""
        return any([
            self.read_permission,
            self.read_all_permission,
            self.create_permission,
            self.update_permission,
            self.update_all_permission,
            self.delete_permission,
            self.delete_all_permission,
        ])

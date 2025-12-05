from django.db import models


class BusinessElement(models.Model):
    """
    Модель для хранения business-элементов приложения
    """
    name = models.CharField(
        max_length=100,
        verbose_name='Название элемента'
    )
    owner = models.ForeignKey(
        "users.User",
        on_delete=models.SET_NULL,
        verbose_name="Владелец элемента",
        help_text="Укажите владельца элемента",
        blank=True,
        null=True,
    )
    description = models.TextField(
        blank=True,
        verbose_name='Описание элемента'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активный элемент'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )

    class Meta:
        verbose_name = 'Элемент приложения'
        verbose_name_plural = 'Элементы приложения'

    def __str__(self):
        return self.name

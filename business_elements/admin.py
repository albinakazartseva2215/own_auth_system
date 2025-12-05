from django.contrib import admin

from business_elements.models import BusinessElement


@admin.register(BusinessElement)
class BusinessElementAdmin(admin.ModelAdmin):
    """Класс администрирования позволяет контролировать отображение и поведение модели User
    в интерфейсе администратора"""

    list_display = [field.name for field in BusinessElement._meta.fields]

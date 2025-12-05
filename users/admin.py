from django.contrib import admin

from users.models import User, Role, AccessRolesRules


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    """Класс администрирования позволяет контролировать отображение и поведение модели User
    в интерфейсе администратора"""

    list_display = (
        'id',
        'email',
    )


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    """Класс администрирования позволяет контролировать отображение и поведение модели User
    в интерфейсе администратора"""

    list_display = [field.name for field in Role._meta.fields]


@admin.register(AccessRolesRules)
class AccessRolesRulesAdmin(admin.ModelAdmin):
    """Класс администрирования позволяет контролировать отображение и поведение модели User
    в интерфейсе администратора"""

    list_display = [field.name for field in AccessRolesRules._meta.fields]

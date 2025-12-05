from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from users.models import User, Role, AccessRolesRules


class UserRegistrationSerializer(serializers.ModelSerializer):
    """Сериализатор модели User"""
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('full_name', 'email', 'password', 'password_confirm')
        extra_kwargs = {
            'password': {'write_only': True},
            'email': {'required': True}
        }

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Пользователь с таким email уже существует.")
        return value

    def validate(self, attrs):
        password = attrs.get('password')
        password_confirm = attrs.pop('password_confirm')

        if password != password_confirm:
            raise serializers.ValidationError({"password_confirm": "Пароли не совпадают."})

        try:
            validate_password(password)
        except serializers.ValidationError as e:
            raise serializers.ValidationError({"password": list(e)})

        return attrs


class UserProfileSerializer(serializers.ModelSerializer):
    role_name = serializers.CharField(source='role.name', read_only=True)
    role_display = serializers.CharField(source='role.get_name_display', read_only=True)

    class Meta:
        model = User
        fields = ('id', 'email', 'role_name', 'role_display', 'full_name',
                  'image', 'created_at', 'updated_at')
        read_only_fields = ('id', 'email', 'created_at', 'updated_at')


class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ('id', 'name', 'description', 'permissions', 'is_active')
        read_only_fields = ('id',)


class AccessRolesRulesSerializer(serializers.ModelSerializer):
    element_name = serializers.CharField(source='element.name', read_only=True)
    role_name = serializers.CharField(source='role.name', read_only=True)

    class Meta:
        model = AccessRolesRules
        fields = '__all__'


class AccessRolesRulesUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccessRolesRules
        fields = [
            'read_permission', 'read_all_permission', 'create_permission',
            'update_permission', 'update_all_permission', 'delete_permission',
            'delete_all_permission',
        ]

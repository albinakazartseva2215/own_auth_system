from rest_framework import viewsets, status
from rest_framework.generics import CreateAPIView, DestroyAPIView, UpdateAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from users.models import Role, User, AccessRolesRules
from users.permissions import IsAdmin, IsActiveUser
from users.serializers import RoleSerializer, UserProfileSerializer, UserRegistrationSerializer, \
    AccessRolesRulesSerializer


class UserCreateAPIView(CreateAPIView):
    """Класс предназначен для обработки запросов на создание нового пользователя"""

    serializer_class = UserRegistrationSerializer
    queryset = User.objects.all()
    permission_classes = (AllowAny,)

    def perform_create(self, serializer):
        # Создаёт экземпляр User из валидных данных, принудительно устанавливает is_active=True
        user = serializer.save()
        user.set_password(serializer.validated_data["password"])
        user.is_active = True
        user.save()


class UserDestroyAPIView(DestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = (
        IsAuthenticated,
        IsActiveUser,
    )

    def get_object(self):
        return self.request.user

    def perform_destroy(self, instance):
        instance.is_active = False
        instance.save()

    def destroy(self, request, *args, **kwargs):
        self.perform_destroy(self.get_object())
        return Response(
            {"message": "Ваш аккаунт успешно деактивирован"},
            status=status.HTTP_200_OK
        )


class UserUpdateAPIView(UpdateAPIView):
    queryset = User.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = (
        IsAuthenticated,
        IsActiveUser,
    )

    def get_object(self):
        return self.request.user


class RoleViewSet(viewsets.ModelViewSet):
    queryset = Role.objects.filter(is_active=True)
    serializer_class = RoleSerializer
    permission_classes = [IsAdmin]


class AccessRolesRulesViewSet(viewsets.ModelViewSet):
    queryset = AccessRolesRules.objects.all
    serializer_class = AccessRolesRulesSerializer
    permission_classes = [IsAdmin]

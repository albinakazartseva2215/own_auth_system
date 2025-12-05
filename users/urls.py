from django.urls import path
from rest_framework.permissions import AllowAny
from rest_framework.routers import SimpleRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from users.apps import UsersConfig
from users.views import RoleViewSet, UserCreateAPIView, UserUpdateAPIView, UserDestroyAPIView, AccessRolesRulesViewSet

app_name = UsersConfig.name

router = SimpleRouter()
router.register('roles', RoleViewSet, basename='roles')
router.register('access_roles_rules', AccessRolesRulesViewSet, basename='access_roles_rules')

urlpatterns = [
    path('register/', UserCreateAPIView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(permission_classes=(AllowAny,)), name="login"),
    path('token/refresh/', TokenRefreshView.as_view(permission_classes=(AllowAny,)), name="token_refresh"),
    path('user/update/<int:pk>/', UserUpdateAPIView.as_view(), name='update'),
    path('user/soft_delete/<int:pk>/', UserDestroyAPIView.as_view(), name='soft_delete'),
]

urlpatterns += router.urls

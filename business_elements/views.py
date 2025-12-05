from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from business_elements.models import BusinessElement
from business_elements.serializers import BusinessElementSerializer
from users.permissions import IsActiveUser, IsAdmin, IsManager, IsGuest


class BusinessElementViewSet(viewsets.ModelViewSet):
    queryset = BusinessElement.objects.filter(is_active=True)
    serializer_class = BusinessElementSerializer

    def perform_create(self, serializer):
        business_element = serializer.save()
        business_element.owner = self.request.user
        business_element.save()

    def get_permissions(self):
        if self.action == 'create':
            self.permission_classes = [IsAuthenticated, IsActiveUser]
        elif self.action == 'destroy':
            self.permission_classes = [IsAuthenticated, IsActiveUser]
        elif self.action in ['update', 'partial_update', 'retrieve']:
            self.permission_classes = [IsAuthenticated, IsActiveUser | IsManager]
        else:
            self.permission_classes = [IsGuest]
        return [permission() for permission in self.permission_classes]

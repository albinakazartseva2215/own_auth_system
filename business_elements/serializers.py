from rest_framework.serializers import ModelSerializer

from business_elements.models import BusinessElement


class BusinessElementSerializer(ModelSerializer):
    """Сериализатор модели BusinessElement"""

    class Meta:
        model = BusinessElement
        fields = "__all__"

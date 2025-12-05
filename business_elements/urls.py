from rest_framework.routers import SimpleRouter

from business_elements.apps import BusinessElementsConfig
from business_elements.views import BusinessElementViewSet

app_name = BusinessElementsConfig.name

router = SimpleRouter()
router.register('business_elements', BusinessElementViewSet, basename='business_elements')

urlpatterns = router.urls

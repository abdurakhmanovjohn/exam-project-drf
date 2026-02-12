from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    UserConversationAPIView,
    AdminConversationViewSet,
)

router = DefaultRouter()
router.register(
    "admin/conversations",
    AdminConversationViewSet,
    basename="admin-conversations",
)

urlpatterns = [
    path("my/", UserConversationAPIView.as_view()),
] + router.urls
from rest_framework.routers import DefaultRouter
from .views import WalletViewSet, TransferViewSet

router = DefaultRouter()
router.register("wallets", WalletViewSet, basename="wallets")
router.register("transfers", TransferViewSet, basename="transfers")

urlpatterns = router.urls
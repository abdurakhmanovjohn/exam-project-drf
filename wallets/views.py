from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import action

from .models import Wallet, Transfer
from .serializers import (
    WalletSerializer,
    WalletUpdateSerializer,
    TransferSerializer,
)


class WalletViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = WalletSerializer

    def get_queryset(self):
        return Wallet.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_serializer_class(self):
        if self.action == "update" or self.action == "partial_update":
            return WalletUpdateSerializer
        return WalletSerializer

    def perform_destroy(self, instance):
        if instance.name == "Cash":
            raise ValueError("Default wallet cannot be deleted")
        instance.delete()

class TransferViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = TransferSerializer

    def get_queryset(self):
        return Transfer.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
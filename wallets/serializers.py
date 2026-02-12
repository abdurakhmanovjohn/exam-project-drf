from rest_framework import serializers

from .models import Wallet, Transfer
from .services import apply_transfer

class WalletSerializer(serializers.ModelSerializer):
    class Meta:
        model = Wallet
        fields = (
            "id",
            "name",
            "currency",
            "balance",
            "created_at",
        )
        read_only_fields = ("balance", "created_at")


class WalletUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Wallet
        fields = ("name",)


class TransferSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transfer
        fields = (
            "id",
            "from_wallet",
            "to_wallet",
            "amount_from",
            "amount_to",
            "exchange_rate",
            "date",
            "created_at",
        )
        read_only_fields = (
            "amount_to",
            "exchange_rate",
            "created_at",
        )

    def validate(self, attrs):
        user = self.context["request"].user

        if attrs["from_wallet"].user != user:
            raise serializers.ValidationError("Invalid source wallet")

        if attrs["to_wallet"].user != user:
            raise serializers.ValidationError("Invalid destination wallet")

        return attrs

    def create(self, validated_data):
        from_wallet = validated_data["from_wallet"]
        to_wallet = validated_data["to_wallet"]
        amount = validated_data["amount_from"]

        rate, amount_to = apply_transfer(
            from_wallet=from_wallet,
            to_wallet=to_wallet,
            amount=amount,
        )

        transfer = Transfer.objects.create(
            user=self.context["request"].user,
            from_wallet=from_wallet,
            to_wallet=to_wallet,
            amount_from=amount,
            amount_to=amount_to,
            exchange_rate=rate,
        )

        return transfer
    
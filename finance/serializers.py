from rest_framework import serializers

from .models import Category, Income, Expense
from .services import apply_income, apply_expense


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = (
            "id",
            "name",
            "type",
            "created_at",
        )
        read_only_fields = ("created_at",)


class IncomeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Income
        fields = (
            "id",
            "wallet",
            "category",
            "amount",
            "currency",
            "date",
            "created_at",
        )
        read_only_fields = ("created_at",)

    def validate(self, attrs):
        user = self.context["request"].user

        if attrs["wallet"].user != user:
            raise serializers.ValidationError("Invalid wallet")

        if attrs.get("category") and attrs["category"].user != user:
            raise serializers.ValidationError("Invalid category")

        return attrs

    def create(self, validated_data):
        wallet = validated_data["wallet"]
        amount = validated_data["amount"]
        currency = validated_data["currency"]

        income = Income.objects.create(**validated_data)

        apply_income(wallet, amount, currency)

        return income


class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = (
            "id",
            "wallet",
            "category",
            "amount",
            "currency",
            "date",
            "created_at",
        )
        read_only_fields = ("created_at",)

    def validate(self, attrs):
        user = self.context["request"].user

        if attrs["wallet"].user != user:
            raise serializers.ValidationError("Invalid wallet")

        if attrs.get("category") and attrs["category"].user != user:
            raise serializers.ValidationError("Invalid category")

        return attrs

    def create(self, validated_data):
        wallet = validated_data["wallet"]
        amount = validated_data["amount"]
        currency = validated_data["currency"]

        apply_expense(wallet, amount, currency)

        expense = Expense.objects.create(**validated_data)

        return expense
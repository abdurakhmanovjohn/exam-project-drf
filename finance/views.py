from datetime import timedelta
from django.utils import timezone

from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from wallets.models import Transfer
from core.services.currency import convert_amount

from .models import Category, Income, Expense
from .serializers import (
    CategorySerializer,
    IncomeSerializer,
    ExpenseSerializer,
)


class CategoryViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = CategorySerializer

    def get_queryset(self):
        qs = Category.objects.filter(user=self.request.user)

        category_type = self.request.query_params.get("type")
        if category_type:
            qs = qs.filter(type=category_type)

        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class IncomeViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = IncomeSerializer

    def get_queryset(self):
        return Income.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class ExpenseViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = ExpenseSerializer

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class ReportsAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        period = request.query_params.get("period", "monthly")
        base_currency = request.query_params.get("currency", "UZS")

        today = timezone.now().date()

        if period == "daily":
            start_date = today
        elif period == "weekly":
            start_date = today - timedelta(days=7)
        else:
            start_date = today.replace(day=1)

        incomes = Income.objects.filter(
            user=request.user,
            date__gte=start_date,
        )

        expenses = Expense.objects.filter(
            user=request.user,
            date__gte=start_date,
        )

        income_total = 0
        expense_total = 0

        for inc in incomes:
            income_total += convert_amount(
                inc.amount,
                inc.currency,
                base_currency,
            )

        for exp in expenses:
            expense_total += convert_amount(
                exp.amount,
                exp.currency,
                base_currency,
            )

        return Response({
            "income_total": round(income_total, 2),
            "expense_total": round(expense_total, 2),
            "net": round(income_total - expense_total, 2),
            "currency": base_currency,
        })
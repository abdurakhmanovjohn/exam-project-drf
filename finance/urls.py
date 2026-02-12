from rest_framework.routers import DefaultRouter
from django.urls import path

from .views import (
    CategoryViewSet,
    IncomeViewSet,
    ExpenseViewSet,
    ReportsAPIView,
)

router = DefaultRouter()
router.register("categories", CategoryViewSet, basename="categories")
router.register("incomes", IncomeViewSet, basename="incomes")
router.register("expenses", ExpenseViewSet, basename="expenses")

urlpatterns = router.urls + [
    path("reports/", ReportsAPIView.as_view()),
]
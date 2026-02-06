from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
import random
from decimal import Decimal

from django.contrib.auth import get_user_model
from api_expenses.models import Expense
from api_budgets.models import BudgetCategory, Budget

User = get_user_model()


class Command(BaseCommand):
    help = "Seed database with 30 days of expenses"

    def handle(self, *args, **kwargs):
        user = User.objects.first()
        if not user:
            self.stdout.write(self.style.ERROR("No users found"))
            return

        categories = ['Food', 'Travel', 'Bills', 'Shopping']

        category_objs = []
        for name in categories:
            cat, _ = BudgetCategory.objects.get_or_create(
                user=user,
                name=name
            )
            category_objs.append(cat)

        today = timezone.now().date()

        for i in range(30):
            expense_date = today - timedelta(days=i)

            Expense.objects.create(
                user=user,
                category=random.choice(category_objs),
                amount=Decimal(random.randint(100, 1500)),
                notes=f"Auto expense {i+1}",
                date=expense_date
            )

        self.stdout.write(
            self.style.SUCCESS("✅ Seeded 30 days of expenses successfully")
        )

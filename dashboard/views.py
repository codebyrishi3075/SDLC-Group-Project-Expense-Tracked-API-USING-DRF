from datetime import date, datetime, timedelta
from django.db.models import Sum
from rest_framework.decorators import api_view
from rest_framework.response import Response

from api_expenses.models import Expense
from api_budgets.models import Budget
from usersettings.models import UserSettings


@api_view(['GET'])
def dashboard_summary(request):
    user = request.user

    # ---------------- DATE HANDLING ----------------
    month_param = request.GET.get('month')
    from_param = request.GET.get('from')
    to_param = request.GET.get('to')

    if from_param and to_param:
        start_date = datetime.strptime(from_param, "%Y-%m-%d").date()
        end_date = datetime.strptime(to_param, "%Y-%m-%d").date()

    elif month_param:
        year, month = map(int, month_param.split('-'))
        start_date = date(year, month, 1)
        end_date = (
            date(year + 1, 1, 1) if month == 12
            else date(year, month + 1, 1)
        ) - timedelta(days=1)

    else:
        today = date.today()
        start_date = date(today.year, today.month, 1)
        end_date = today

    # ---------------- USER SETTINGS ----------------
    settings_obj, _ = UserSettings.objects.get_or_create(user=user)

    # ---------------- EXPENSES ----------------
    expenses = Expense.objects.filter(
        user=user,
        date__range=[start_date, end_date]
    )

    total_expense = expenses.aggregate(
        total=Sum('amount')
    )['total'] or 0

    category_expenses = (
        expenses
        .values('category_id', 'category__name')
        .annotate(total=Sum('amount'))
    )

    # ---------------- BUDGETS (FIGMA RULE) ----------------
    # Budget is ALWAYS taken from the month of start_date
    budget_month = date(start_date.year, start_date.month, 1)

    budgets = Budget.objects.filter(
        user=user,
        month=budget_month
    ).select_related('category')

    budget_map = {
        b.category.id: b.amount
        for b in budgets
    }

    # ---------------- BUILD RESPONSE ----------------
    categories = []
    remaining_budget = 0

    for cat in category_expenses:
        cat_id = cat['category_id']
        name = cat['category__name'] or 'Uncategorized'
        spent = cat['total']
        budget = budget_map.get(cat_id, 0)
        remaining = budget - spent

        # Do NOT allow negative remaining to reduce total
        remaining_budget += max(remaining, 0)

        categories.append({
            'category': name,
            'spent': float(spent),
            'budget': float(budget),
            'remaining': float(remaining),
            'exceeded': spent > budget if budget else False
        })

    return Response({
        'currency': settings_obj.currency,
        'from': start_date,
        'to': end_date,
        'total_expense': float(total_expense),
        'remaining_budget': float(remaining_budget),
        'categories': categories,
    })

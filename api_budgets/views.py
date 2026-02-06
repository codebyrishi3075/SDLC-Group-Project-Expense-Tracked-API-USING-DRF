from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status

from .models import BudgetCategory, Budget
from .serializers import BudgetCategorySerializer, BudgetSerializer
from api_expenses.models import Expense
from datetime import date
from django.db.models import Sum


# ------------------CREATE Category---------------------------
@api_view(['POST'])
def create_category(request: Request) -> Response:
    try:
        serializer = BudgetCategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        category = BudgetCategory.objects.create(
            user=request.user,
            name=serializer.validated_data['name']
        )

        return Response({
            'message': 'Category created successfully',
            'category': BudgetCategorySerializer(category).data
        }, status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({
            'error': str(e),
            'message': 'Failed to create category'
        }, status=status.HTTP_400_BAD_REQUEST)
    
# ------------------LIST Categories (user-scoped)---------------------------
@api_view(['GET'])
def list_categories(request: Request) -> Response:
    try:
        categories = BudgetCategory.objects.filter(user=request.user)
        serializer = BudgetCategorySerializer(categories, many=True)
        return Response({
            'message': 'Categories retrieved successfully',
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e),
            'message': 'Failed to retrieve categories'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# ------------------UPDATE Category (own only)---------------------------
@api_view(['PUT'])
def update_category(request: Request, pk:int) -> Response:
    try:
        category = BudgetCategory.objects.filter(
            pk=pk,
            user=request.user
        ).first()

        if not category:
            return Response(
                {'error': 'Category not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = BudgetCategorySerializer(
            category,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            'message': 'Category updated successfully',
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'message': 'Failed to update category',
            'error': category.name + ' is being used in a budget. Please update or delete the associated budget before changing this category.' if 'UNIQUE constraint' in str(e) else str(e),
        }, status=status.HTTP_400_BAD_REQUEST)

# ------------------DELETE Category (own only)---------------------------
@api_view(['DELETE'])
def delete_category(request: Request, pk:int) -> Response:
    try:
        category = BudgetCategory.objects.filter(
            pk=pk,
            user=request.user
        ).first()

        if not category:
            return Response(
                {'error': 'Category not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        category.delete()
        return Response({'message': 'Category deleted successfully'}, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e),
            'message': 'Failed to delete category'
        }, status=status.HTTP_400_BAD_REQUEST)



# ------------------CREATE Budget---------------------------
@api_view(['POST'])
def create_budget(request: Request) -> Response:
    try:
        serializer = BudgetSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        category = serializer.validated_data['category']
        month_raw = serializer.validated_data['month']

        # Normalize incoming month to the first day of the month
        month = date(month_raw.year, month_raw.month, 1)

        # Check if budget already exists for this user, category, and month
        existing_budget = Budget.objects.filter(
            user=request.user,
            category=category,
            month=month
        ).first()
        
        if existing_budget:
            return Response({
                'error': 'Budget already set for this month. Please update the existing budget or delete it first.',
                'message': 'Failed to create budget'
            }, status=status.HTTP_400_BAD_REQUEST)

        budget = Budget.objects.create(
            user=request.user,
            category=category,
            month=month,
            amount=serializer.validated_data['amount'],
        )

        return Response({
            'message': 'Budget Amount set successfully',
            'data': BudgetSerializer(budget).data
        }, status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({
            'error': str(e),
            'message': 'Failed to create budget'
        }, status=status.HTTP_400_BAD_REQUEST)


# ------------------LIST Budgets (filter by month)---------------------------

@api_view(['GET'])
def list_budgets(request: Request) -> Response:
    try:
        month = request.GET.get('month')  # accepts YYYY-MM-DD or YYYY-MM

        budgets = Budget.objects.filter(user=request.user)
        if month:
            try:
                parts = month.split('-')
                year = int(parts[0])
                month_num = int(parts[1])
                month_start = date(year, month_num, 1)
                budgets = budgets.filter(month=month_start)
            except Exception:
                # if parsing fails, fallback to exact match
                budgets = budgets.filter(month=month)

        serializer = BudgetSerializer(budgets, many=True)
        return Response({
            'message': 'Budgets Limit retrieved successfully',
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e),
            'message': 'Failed to retrieve budgets'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

# ------------------UPDATE Budget (own only)---------------------------
@api_view(['PUT'])
def update_budget(request: Request, pk: int) -> Response:
    try:
        budget = Budget.objects.filter(
            pk=pk,
            user=request.user
        ).first()

        if not budget:
            return Response(
                {'error': 'Budget not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = BudgetSerializer(
            budget,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        # Determine target category and normalize month if provided
        new_category = serializer.validated_data.get('category', budget.category)
        if 'month' in serializer.validated_data:
            month_raw = serializer.validated_data['month']
            month_normalized = date(month_raw.year, month_raw.month, 1)
        else:
            month_normalized = budget.month

        # Check for conflicts with other budgets for same user/category/month
        conflict = Budget.objects.filter(
            user=request.user,
            category=new_category,
            month=month_normalized
        ).exclude(pk=budget.pk).first()

        if conflict:
            return Response({
                'error': 'Another budget already exists for this category and month. Please modify or delete it first.',
                'message': 'Failed to update budget'
            }, status=status.HTTP_400_BAD_REQUEST)

        # Save, overriding month if it was provided to ensure normalized value
        save_kwargs = {}
        if 'month' in serializer.validated_data:
            save_kwargs['month'] = month_normalized

        serializer.save(**save_kwargs)

        return Response({
            'message': 'Budget Limit updated successfully',
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e),
            'message': 'Failed to update budget'
        }, status=status.HTTP_400_BAD_REQUEST)

# ------------------DELETE Budget (own only)---------------------------
@api_view(['DELETE'])
def delete_budget(request: Request, pk: int) -> Response:
    try:
        budget = Budget.objects.filter(
            pk=pk,
            user=request.user
        ).first()

        if not budget:
            return Response(
                {'error': 'Budget not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        budget.delete()
        return Response({
            'message': 'Budget Limit deleted successfully'
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e),
            'message': 'Failed to delete budget'
        }, status=status.HTTP_400_BAD_REQUEST)
    
# -------------------Budget Utilizations Summary (monthly)---------------------------

@api_view(['GET'])
def budget_utilization(request):
    try:
        user = request.user

        # -------- Month Handling --------
        month_param = request.GET.get('month')
        if month_param:
            try:
                parts = month_param.split('-')
                year = int(parts[0])
                month_num = int(parts[1])
                month_start = date(year, month_num, 1)
            except Exception:
                # fallback to current month if parsing fails
                today = date.today()
                month_start = date(today.year, today.month, 1)
        else:
            today = date.today()
            month_start = date(today.year, today.month, 1)

        # -------- Budgets for Month --------
        budgets = Budget.objects.filter(
            user=user,
            month=month_start
        ).select_related('category')

        response_data = []
        total_budget = 0
        total_spent = 0

        for budget in budgets:
            spent = (
                Expense.objects.filter(
                    user=user,
                    category=budget.category,
                    date__gte=month_start
                )
                .aggregate(total=Sum('amount'))['total'] or 0
            )

            remaining = budget.amount - spent
            exceeded = spent > budget.amount

            total_budget += budget.amount
            total_spent += spent

            response_data.append({
                'category_id': budget.category.id,
                'category': budget.category.name,
                'budget': budget.amount,
                'spent': spent,
                'remaining': remaining,
                'exceeded': exceeded,
                'percentage_used': round((spent / budget.amount) * 100, 2)
                if budget.amount > 0 else 0
            })

        return Response({
            'message': 'Budget utilization retrieved successfully',
            'month': month_start.strftime('%Y-%m'),
            'total_budget': total_budget,
            'total_spent': total_spent,
            'overall_remaining': total_budget - total_spent,
            'data': response_data
        })
    except Exception as e:
        return Response({
            'error': str(e),
            'message': 'Failed to retrieve budget utilization'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

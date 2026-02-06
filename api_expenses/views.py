from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.core.paginator import Paginator

from .models import Expense
from .serializers import ExpenseSerializer
from django.db.models import Q


# ------------------Create Expenses (user-scoped with pagination)---------------------------
@api_view(['POST'])
def create_expense(request):
    try:
        serializer = ExpenseSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        expense = serializer.save(user=request.user)

        return Response({
            'message': 'Expense created successfully',
            'data': ExpenseSerializer(expense).data
        }, status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({
            'error': str(e),
            'message': 'Failed to create expense'
        }, status=status.HTTP_400_BAD_REQUEST)
        
# ----------------------Updated Expenses with Search (user-scoped with pagination)-----------------------
@api_view(['GET'])
def list_expenses(request):
    try:
        user = request.user
        expenses_qs = Expense.objects.filter(user=user)

        # 🔍 Search (description)
        search = request.GET.get('search')
        if search:
            expenses_qs = expenses_qs.filter(
                Q(notes__icontains=search)
            )

        # 🗂 Filter by category
        category_id = request.GET.get('category')
        if category_id:
            expenses_qs = expenses_qs.filter(category_id=category_id)
    
        # 📅 Date range filter
        from_date = request.GET.get('from')
        to_date = request.GET.get('to')

        if from_date and to_date:
            expenses_qs = expenses_qs.filter(
                date__range=[from_date, to_date]
            )

        # Handle empty queryset after all filters
        if not expenses_qs.exists():
            return Response({
                'message': 'No expenses found matching the criteria',
                'data': []
            }, status=status.HTTP_200_OK)

        # 📄 Pagination
        page_number = request.GET.get('page', 1)
        paginator = Paginator(expenses_qs, 10)
        page = paginator.get_page(page_number)

        serializer = ExpenseSerializer(page, many=True)

        return Response({
            'message': 'Expenses retrieved successfully',
            'count': paginator.count,
            'num_pages': paginator.num_pages,
            'current_page': page.number,
            'data': serializer.data
        })
    except Exception as e:
        return Response({
            'error': str(e),
            'message': 'Failed to retrieve expenses'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    
# ------------------UPDATE Expense (own only)---------------------------
@api_view(['PUT'])
def update_expense(request, pk):
    try:
        expense = Expense.objects.filter(
            pk=pk,
            user=request.user
        ).first()

        if not expense:
            return Response(
                {'error': 'Expense not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ExpenseSerializer(
            expense,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            'message': 'Expense updated successfully',
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e),
            'message': 'Failed to update expense'
        }, status=status.HTTP_400_BAD_REQUEST)

# ------------------DELETE Expense (own only)---------------------------
@api_view(['DELETE'])
def delete_expense(request, pk):
    try:
        expense = Expense.objects.filter(
            pk=pk,
            user=request.user
        ).first()

        if not expense:
            return Response(
                {'error': 'Expense not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        expense.delete()
        return Response({
            'message': 'Expense deleted successfully'
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e),
            'message': 'Failed to delete expense'
        }, status=status.HTTP_400_BAD_REQUEST)


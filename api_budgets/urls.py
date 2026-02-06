from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_categories),
    path('create/', views.create_category),
    path('update/<int:pk>/', views.update_category),
    path('delete/<int:pk>/', views.delete_category),

    # Budget endpoints can be added here Monthly Budget Management
    path('budgets/', views.list_budgets),
    path('budgets/create/', views.create_budget),
    path('budgets/<int:pk>/update/', views.update_budget),
    path('budgets/<int:pk>/delete/', views.delete_budget),
    path('budgets/utilization/', views.budget_utilization),


]

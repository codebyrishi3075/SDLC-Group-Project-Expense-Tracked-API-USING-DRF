from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_expenses),
    path('create/', views.create_expense),
    path('update/<int:pk>/', views.update_expense),
    path('delete/<int:pk>/', views.delete_expense),
]

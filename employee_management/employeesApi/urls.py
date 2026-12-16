from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import *
from .Api_view import EmployeeViewSet

urlpatterns = [
    path('', EmployeeListView.as_view(), name='employee_list'),
    path('add/', EmployeeCreateView.as_view(), name='employee_create'),
    path('edit/<int:pk>/', EmployeeUpdateView.as_view(), name='employee_update'),
    path('delete/<int:pk>/', EmployeeDeleteView.as_view(), name='employee_delete'),
]

router = DefaultRouter()
router.register('api/employees', EmployeeViewSet)
urlpatterns += router.urls
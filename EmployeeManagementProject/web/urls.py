from django.urls import path
from .views import LoginView, RegisterView, DashboardView, BuilderView, EmployeesView, EmployeeFormView, ProfileView

app_name = 'web'

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),
    path('login/', LoginView.as_view(), name='login'),
    path('register/', RegisterView.as_view(), name='register'),
    path('builder/', BuilderView.as_view(), name='builder'),
    path('employees/', EmployeesView.as_view(), name='employees'),
    path('employees/form/', EmployeeFormView.as_view(), name='employee_form'),
    path('profile/', ProfileView.as_view(), name='profile_view'),
]

from django.views.generic import TemplateView

class LoginView(TemplateView):
    template_name = "web/login.html"

class RegisterView(TemplateView):
    template_name = "web/register.html"

class DashboardView(TemplateView):
    template_name = "web/dashboard.html"

class BuilderView(TemplateView):
    template_name = "web/builder.html"

class EmployeesView(TemplateView):
    template_name = "web/employees.html"

class EmployeeFormView(TemplateView):
    template_name = "web/employee_form.html"

class ProfileView(TemplateView):
    template_name = "web/profile.html"

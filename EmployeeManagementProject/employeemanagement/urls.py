from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('users.urls')),
    path('api/', include('forms.urls')),
    path('api/', include('employees.urls')),
    path('', include('web.urls')),
]

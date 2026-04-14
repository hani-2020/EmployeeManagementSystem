from rest_framework import viewsets, permissions
from .models import Employee, EmployeeData
from .serializers import EmployeeSerializer
from forms.models import Field
from django.db.models import Q

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        queryset = Employee.objects.all()
        params = self.request.query_params
        
        for label, value in params.items():
            if label in ['page', 'limit', 'ordering', 'search']: continue
            
            matching_fields = Field.objects.filter(label__iexact=label)
            if matching_fields.exists():
                queryset = queryset.filter(data__field__label__iexact=label, data__value__icontains=value)
        
        return queryset.distinct()
        
    def perform_create(self, serializer):
        serializer.save()

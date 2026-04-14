from rest_framework import serializers
from .models import Employee, EmployeeData
from forms.models import Field, Form

class EmployeeDataSerializer(serializers.ModelSerializer):
    field_label = serializers.ReadOnlyField(source='field.label')
    field_type = serializers.ReadOnlyField(source='field.field_type')

    class Meta:
        model = EmployeeData
        fields = ('id', 'field', 'field_label', 'field_type', 'value')

class EmployeeSerializer(serializers.ModelSerializer):
    data = EmployeeDataSerializer(many=True, read_only=True)
    form_name = serializers.ReadOnlyField(source='form.name')
    dynamic_data = serializers.JSONField(write_only=True, required=False)

    class Meta:
        model = Employee
        fields = ('id', 'form', 'form_name', 'data', 'dynamic_data', 'created_at', 'updated_at')

    def create(self, validated_data):
        dynamic_data = validated_data.pop('dynamic_data', {})
        employee = Employee.objects.create(**validated_data)
        
        for field_id, value in dynamic_data.items():
            try:
                field = Field.objects.get(id=field_id, form=employee.form)
                EmployeeData.objects.create(employee=employee, field=field, value=str(value))
            except Field.DoesNotExist:
                pass
        return employee

    def update(self, instance, validated_data):
        dynamic_data = validated_data.pop('dynamic_data', {})
        instance = super().update(instance, validated_data)
        
        if dynamic_data:
            for field_id, value in dynamic_data.items():
                try:
                    field = Field.objects.get(id=field_id, form=instance.form)
                    EmployeeData.objects.update_or_create(
                        employee=instance, field=field, 
                        defaults={'value': str(value)}
                    )
                except Field.DoesNotExist:
                    pass
        return instance

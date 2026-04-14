from rest_framework import viewsets, status, permissions, generics
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Form, Field
from .serializers import FormSerializer, FieldSerializer

class FormViewSet(viewsets.ModelViewSet):
    queryset = Form.objects.all()
    serializer_class = FormSerializer
    permission_classes = (permissions.IsAuthenticated,)

class FieldView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def post(self, request, form_id):
        try:
            form = Form.objects.get(id=form_id)
        except Form.DoesNotExist:
            return Response({"error": "Form not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = FieldSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(form=form)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class FieldDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Field.objects.all()
    serializer_class = FieldSerializer
    permission_classes = (permissions.IsAuthenticated,)

class ReorderFieldsView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def patch(self, request, form_id):
        field_ids = request.data.get('field_ids', [])
        for index, field_id in enumerate(field_ids):
            Field.objects.filter(id=field_id, form_id=form_id).update(order=index)
        return Response({"status": "reordered"}, status=status.HTTP_200_OK)

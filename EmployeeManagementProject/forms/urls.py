from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FormViewSet, FieldView, FieldDetailView, ReorderFieldsView

router = DefaultRouter()
router.register(r'forms', FormViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('forms/<int:form_id>/fields/', FieldView.as_view(), name='field_list_create'),
    path('fields/<int:pk>/', FieldDetailView.as_view(), name='field_detail'),
    path('forms/<int:form_id>/fields/reorder/', ReorderFieldsView.as_view(), name='reorder_fields'),
]

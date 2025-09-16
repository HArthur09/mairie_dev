from .views import MariageViewSet, DocumentMariageViewSet, PersonnesViewSet
from rest_framework.routers import DefaultRouter
from django.urls import path, include


router = DefaultRouter()
router.register(r'mariages', MariageViewSet, basename='mariage')
router.register(r'documents', DocumentMariageViewSet, basename='documentmariage')
router.register(r'personnes', PersonnesViewSet, basename='personnes')

urlpatterns = [
    path("", include(router.urls))
]
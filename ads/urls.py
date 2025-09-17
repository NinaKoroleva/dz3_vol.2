from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import AdViewSet
router = DefaultRouter()
router.register('ads', AdViewSet, basename='ad')
urlpatterns = [ path('', include(router.urls)), ]

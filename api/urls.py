from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FoodViewSet, TrainingViewSet


router = DefaultRouter()
router.register('food', FoodViewSet, basename='food')
router.register('training', TrainingViewSet, basename='training')

urlpatterns = [
    path('', include(router.urls)),
]

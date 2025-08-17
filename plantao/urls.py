from rest_framework.routers import DefaultRouter
from .views import PlantaoView
from django.urls import path, include


router = DefaultRouter()
router.register(r'plantoes', PlantaoView, basename='plantoes')

urlpatterns = [
    path('', include(router.urls)),
]

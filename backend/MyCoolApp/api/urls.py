# backend/app/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TrainerViewSet, MemberViewSet

router = DefaultRouter()
router.register(r'trainers', TrainerViewSet)
router.register(r'members', MemberViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]

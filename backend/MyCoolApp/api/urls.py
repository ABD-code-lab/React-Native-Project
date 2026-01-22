# backend/app/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TrainerViewSet, MemberViewSet, TrainerAttendanceViewSet, TrainerAssignmentViewSet, MemberAttendanceViewSet

router = DefaultRouter()
router.register(r'trainers', TrainerViewSet)
router.register(r'members', MemberViewSet)
router.register(r'trainer-attendance', TrainerAttendanceViewSet)
router.register(r'member-attendance', MemberAttendanceViewSet)
router.register(r'trainer-assignments', TrainerAssignmentViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]

# backend/app/views.py
from rest_framework import viewsets
from .models import Trainer, Member, TrainerAttendance, TrainerAssignment, MemberAttendance
from .serializers import TrainerSerializer, MemberSerializer, TrainerAttendanceSerializer, TrainerAssignmentSerializer, MemberAttendanceSerializer
from rest_framework.parsers import MultiPartParser, FormParser

class TrainerViewSet(viewsets.ModelViewSet):
    queryset = Trainer.objects.all()
    serializer_class = TrainerSerializer
    parser_classes = (MultiPartParser, FormParser)

class MemberViewSet(viewsets.ModelViewSet):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer
    parser_classes = (MultiPartParser, FormParser)

class TrainerAttendanceViewSet(viewsets.ModelViewSet):
    queryset = TrainerAttendance.objects.all()
    serializer_class = TrainerAttendanceSerializer

class MemberAttendanceViewSet(viewsets.ModelViewSet):
    queryset = MemberAttendance.objects.all()
    serializer_class = MemberAttendanceSerializer

class TrainerAssignmentViewSet(viewsets.ModelViewSet):
    queryset = TrainerAssignment.objects.all()
    serializer_class = TrainerAssignmentSerializer
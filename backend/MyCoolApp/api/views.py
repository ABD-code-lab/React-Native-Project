# backend/app/views.py
from rest_framework import viewsets
from .models import Trainer, Member
from .serializers import TrainerSerializer, MemberSerializer

class TrainerViewSet(viewsets.ModelViewSet):
    queryset = Trainer.objects.all()
    serializer_class = TrainerSerializer

class MemberViewSet(viewsets.ModelViewSet):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer

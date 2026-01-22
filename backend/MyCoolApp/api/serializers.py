# backend/app/serializers.py
from rest_framework import serializers
from .models import Trainer, Member, TrainerAttendance, TrainerAssignment, MemberAttendance

class TrainerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trainer
        fields = '__all__'

class MemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = Member
        fields = '__all__'

class TrainerAttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrainerAttendance
        fields = '__all__'

class MemberAttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = MemberAttendance
        fields = '__all__'

class TrainerAssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrainerAssignment
        fields = "__all__"
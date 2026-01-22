# backend/app/models.py
from django.db import models

class Trainer(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    specialization = models.CharField(max_length=100, blank=True, null=True)
    experience_years = models.PositiveIntegerField(default=0)
    profile_image = models.ImageField(upload_to='trainers/', blank=True, null=True)
    date_joined = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Member(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    profile_image = models.ImageField(upload_to='trainers/', blank=True, null=True)
    date_joined = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class TrainerAttendance(models.Model):
    STATUS_CHOICES = [
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('leave', 'Leave'),
    ]

    trainer_name = models.CharField(max_length=100)
    attendance_status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES
    )
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.trainer_name} - {self.attendance_status}"
    
class MemberAttendance(models.Model):
    STATUS_CHOICES = [
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('leave', 'Leave'),
    ]

    member_name = models.CharField(max_length=100)
    attendance_status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES
    )
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.member_name} - {self.attendance_status}"

class TrainerAssignment(models.Model):
    trainer_name = models.CharField(max_length=100)
    member_name = models.CharField(max_length=100)
    date_assigned = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.trainer_name} → {self.member_name}"
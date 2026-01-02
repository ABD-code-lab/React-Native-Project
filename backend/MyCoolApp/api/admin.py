# backend/app/admin.py
from django.contrib import admin
from .models import Trainer

@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'specialization', 'experience_years')
    search_fields = ('first_name', 'last_name', 'email', 'specialization')

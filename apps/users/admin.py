from django.contrib import admin
from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['username', 'full_name', 'email', 'role', 'created_at']
    list_filter = ['role']
    search_fields = ['username', 'full_name', 'email']

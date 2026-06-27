from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Extra Info', {'fields': ('user_type', 'phone', 'city', 'bio', 'profile_pic', 'is_verified')}),
    )
    list_display = ['username', 'email', 'user_type', 'city', 'is_verified']

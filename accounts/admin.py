from django.contrib import admin
from .models import CustomUser
from django.contrib.auth.admin import UserAdmin

# Register your models here.
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'email', 'role', 'is_staff', 'is_active']  # Fields to display in the list view
    list_filter = ['role', 'is_staff', 'is_active']  # Filter options in the admin list view
    search_fields = ['username', 'email']  # Fields to search by in the admin panel
    ordering = ['username']  # Default ordering

    # Define which fields to display in the form when adding or editing a user
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email')}),
        ('Permissions', {'fields': ('role', 'is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'password1', 'password2', 'role', 'is_staff', 'is_active')}
        ),
    )
    
admin.site.register(CustomUser, CustomUserAdmin)
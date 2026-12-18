
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Member

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'role', 'is_active', 'is_staff')
    list_filter = ('role', 'is_active')
    fieldsets = UserAdmin.fieldsets + (
        ('DTU SACCO Role', {'fields': ('role',)}),
    )

@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ('employee_id', 'full_name', 'department', 'gross_salary', 'status', 'membership_date')
    list_filter = ('status', 'department', 'marital_status')
    search_fields = ('employee_id', 'full_name', 'phone_number')

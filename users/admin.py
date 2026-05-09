from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.translation import gettext_lazy as _
from .models import CustomUser, UserActivityLog, PremiumCode


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        (_('Personal info'), {'fields': ('first_name', 'last_name', 'email', 'phone_number', 'bio', 'profile_image')}),
        (_('Account Type'), {'fields': ('account_type', 'is_verified', 'verification_code', 'verification_code_expires', 'premium_expires_at')}),
        (_('Permissions'), {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        (_('Important dates'), {'fields': ('last_login', 'date_joined', 'created_at', 'updated_at')}),
    )
    readonly_fields = ('created_at', 'updated_at', 'date_joined', 'last_login')
    list_display = ('username', 'email', 'account_type', 'is_verified', 'is_active', 'created_at')
    list_filter = ('account_type', 'is_verified', 'is_active', 'created_at')
    search_fields = ('username', 'email', 'first_name', 'last_name', 'phone_number')
    ordering = ('-created_at',)


@admin.register(UserActivityLog)
class UserActivityLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'activity_type', 'ip_address', 'created_at')
    list_filter = ('activity_type', 'created_at')
    search_fields = ('user__username', 'ip_address')
    readonly_fields = ('user', 'activity_type', 'description', 'ip_address', 'user_agent', 'created_at')
    date_hierarchy = 'created_at'

    def has_add_permission(self, request):
        return False


@admin.register(PremiumCode)
class PremiumCodeAdmin(admin.ModelAdmin):
    list_display = ('code', 'duration_days', 'status', 'used_by', 'created_at', 'expires_at')
    list_filter = ('status', 'created_at', 'duration_days')
    search_fields = ('code', 'used_by__username')
    readonly_fields = ('used_at', 'created_at')
    fieldsets = (
        ('Code Information', {
            'fields': ('code', 'status', 'duration_days')
        }),
        ('Usage', {
            'fields': ('used_by', 'used_at', 'expires_at')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

    actions = ['mark_as_active', 'mark_as_expired']

    def mark_as_active(self, request, queryset):
        queryset.filter(status='expired').update(status='active')
    mark_as_active.short_description = "Mark selected as Active"

    def mark_as_expired(self, request, queryset):
        queryset.update(status='expired')
    mark_as_expired.short_description = "Mark selected as Expired"

    def has_add_permission(self, request):
        """Only superusers can add premium codes"""
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        """Only superusers can change premium codes"""
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        """Only superusers can delete premium codes"""
        return request.user.is_superuser

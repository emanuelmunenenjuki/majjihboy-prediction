from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import Prediction, PredictionLike, Comment


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    readonly_fields = ('user', 'created_at', 'updated_at')
    fields = ('user', 'text', 'is_admin_response', 'created_at')


@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ('match', 'prediction_type', 'confidence', 'odds', 'status', 'is_premium', 'created_by', 'created_at')
    list_filter = ('prediction_type', 'confidence', 'status', 'is_premium', 'created_at')
    search_fields = ('match__home_team__name', 'match__away_team__name', 'created_by__username')
    readonly_fields = ('created_at', 'updated_at', 'views_count', 'likes_count')
    inlines = [CommentInline]
    fieldsets = (
        ('Match & Prediction', {
            'fields': ('match', 'prediction_type', 'confidence', 'odds')
        }),
        ('Analysis', {
            'fields': ('analysis',)
        }),
        ('Status & Premium', {
            'fields': ('status', 'is_premium', 'created_by')
        }),
        ('Statistics', {
            'fields': ('views_count', 'likes_count'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    date_hierarchy = 'created_at'

    def has_add_permission(self, request):
        """Only superusers can add predictions"""
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        """Only superusers can change predictions"""
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        """Only superusers can delete predictions"""
        return request.user.is_superuser


@admin.register(PredictionLike)
class PredictionLikeAdmin(admin.ModelAdmin):
    list_display = ('user', 'prediction', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'prediction__match__home_team__name')
    readonly_fields = ('created_at',)

    def has_add_permission(self, request):
        return False


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'prediction', 'is_admin_response', 'created_at')
    list_filter = ('is_admin_response', 'created_at')
    search_fields = ('user__username', 'prediction__match__home_team__name', 'text')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Comment Information', {
            'fields': ('user', 'prediction', 'text', 'is_admin_response')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    date_hierarchy = 'created_at'


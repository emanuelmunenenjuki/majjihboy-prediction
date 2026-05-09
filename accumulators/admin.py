from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import Accumulator, AccumulatorLike


class PredictionInline(admin.TabularInline):
    model = Accumulator.predictions.through
    extra = 1


@admin.register(Accumulator)
class AccumulatorAdmin(admin.ModelAdmin):
    list_display = ('name_display', 'total_odds', 'prediction_count', 'status', 'is_premium', 'created_by', 'created_at')
    list_filter = ('status', 'is_premium', 'created_at')
    search_fields = ('name', 'created_by__username')
    readonly_fields = ('created_at', 'updated_at', 'views_count', 'likes_count', 'prediction_count')
    filter_horizontal = ('predictions',)
    fieldsets = (
        ('Accumulator Information', {
            'fields': ('name', 'description', 'predictions')
        }),
        ('Odds & Status', {
            'fields': ('total_odds', 'status')
        }),
        ('Premium & Creator', {
            'fields': ('is_premium', 'created_by')
        }),
        ('Statistics', {
            'fields': ('views_count', 'likes_count', 'prediction_count'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    date_hierarchy = 'created_at'

    def name_display(self, obj):
        return obj.name or f'Accumulator #{obj.id}'
    name_display.short_description = 'Name'

    def has_add_permission(self, request):
        """Only superusers can add accumulators"""
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        """Only superusers can change accumulators"""
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        """Only superusers can delete accumulators"""
        return request.user.is_superuser


@admin.register(AccumulatorLike)
class AccumulatorLikeAdmin(admin.ModelAdmin):
    list_display = ('user', 'accumulator', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'accumulator__name')
    readonly_fields = ('created_at',)

    def has_add_permission(self, request):
        return False


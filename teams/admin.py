from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import League, Team, Match


@admin.register(League)
class LeagueAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'is_active', 'created_at')
    list_filter = ('is_active', 'country', 'created_at')
    search_fields = ('name', 'country')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('League Information', {
            'fields': ('name', 'country', 'logo', 'description')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def has_add_permission(self, request):
        """Only superusers can add leagues"""
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        """Only superusers can change leagues"""
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        """Only superusers can delete leagues"""
        return request.user.is_superuser


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('name', 'league', 'city', 'is_active', 'created_at')
    list_filter = ('league', 'is_active', 'created_at')
    search_fields = ('name', 'city', 'stadium')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Team Information', {
            'fields': ('name', 'league', 'city', 'stadium', 'founded_year', 'logo', 'description')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def has_add_permission(self, request):
        """Only superusers can add teams"""
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        """Only superusers can change teams"""
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        """Only superusers can delete teams"""
        return request.user.is_superuser


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ('match_display', 'league', 'scheduled_at', 'status', 'score_display', 'created_at')
    list_filter = ('league', 'status', 'scheduled_at')
    search_fields = ('home_team__name', 'away_team__name')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Match Information', {
            'fields': ('home_team', 'away_team', 'league', 'scheduled_at', 'round')
        }),
        ('Result', {
            'fields': ('status', 'home_score', 'away_score')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def match_display(self, obj):
        return f"{obj.home_team.name} vs {obj.away_team.name}"
    match_display.short_description = 'Match'

    def score_display(self, obj):
        if obj.status == 'finished':
            return f"{obj.home_score} - {obj.away_score}"
        return obj.get_status_display()
    score_display.short_description = 'Score/Status'

    def has_add_permission(self, request):
        """Only superusers can add matches"""
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        """Only superusers can change matches"""
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        """Only superusers can delete matches"""
        return request.user.is_superuser

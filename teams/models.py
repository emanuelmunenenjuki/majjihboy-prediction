from django.db import models
from django.utils.translation import gettext_lazy as _


class League(models.Model):
    """Football leagues/divisions"""

    name = models.CharField(
        max_length=100,
        db_index=True
    )
    country = models.CharField(
        max_length=100,
        blank=False,
        null=False,
        default='Unknown'
    )
    logo = models.ImageField(
        upload_to='leagues/',
        blank=True,
        null=True
    )
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("League")
        verbose_name_plural = _("Leagues")
        ordering = ['country', 'name']
        indexes = [
            models.Index(fields=['is_active']),
            models.Index(fields=['country']),
        ]
        unique_together = [['name', 'country']]

    def __str__(self):
        return f"{self.name} ({self.country})"


class Team(models.Model):
    """Football teams"""

    name = models.CharField(
        max_length=100,
        unique=True,
        db_index=True
    )
    league = models.ForeignKey(
        League,
        on_delete=models.CASCADE,
        related_name='teams'
    )
    city = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )
    founded_year = models.IntegerField(blank=True, null=True)
    logo = models.ImageField(
        upload_to='teams/',
        blank=True,
        null=True
    )
    stadium = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Team")
        verbose_name_plural = _("Teams")
        ordering = ['league', 'name']
        indexes = [
            models.Index(fields=['league', 'is_active']),
            models.Index(fields=['name']),
        ]

    def __str__(self):
        return f"{self.name} ({self.league.name})"


class Match(models.Model):
    """Football matches"""

    STATUS_CHOICES = (
        ('scheduled', 'Scheduled'),
        ('live', 'Live'),
        ('finished', 'Finished'),
        ('postponed', 'Postponed'),
        ('cancelled', 'Cancelled'),
    )

    home_team = models.ForeignKey(
        Team,
        on_delete=models.CASCADE,
        related_name='home_matches'
    )
    away_team = models.ForeignKey(
        Team,
        on_delete=models.CASCADE,
        related_name='away_matches'
    )
    league = models.ForeignKey(
        League,
        on_delete=models.CASCADE,
        related_name='matches'
    )
    scheduled_at = models.DateTimeField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='scheduled'
    )
    home_score = models.IntegerField(blank=True, null=True)
    away_score = models.IntegerField(blank=True, null=True)
    round = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Match")
        verbose_name_plural = _("Matches")
        ordering = ['-scheduled_at']
        indexes = [
            models.Index(fields=['status', '-scheduled_at']),
            models.Index(fields=['league', '-scheduled_at']),
        ]

    def __str__(self):
        return f"{self.home_team.name} vs {self.away_team.name}"

    @property
    def result(self):
        """Get the match result"""
        if self.status == 'finished' and self.home_score is not None and self.away_score is not None:
            return f"{self.home_score} - {self.away_score}"
        return "Not played"


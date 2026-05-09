from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator, MaxValueValidator


class Prediction(models.Model):
    """Football match predictions"""

    PREDICTION_TYPES = (
        ('home_win', 'Home Win'),
        ('draw', 'Draw'),
        ('away_win', 'Away Win'),
        ('over_2_5', 'Over 2.5'),
        ('under_2_5', 'Under 2.5'),
        ('gg', 'Both Teams Score'),
        ('ng', 'No Goal'),
        ('custom', 'Custom'),
    )

    CONFIDENCE_LEVELS = (
        ('low', 'Low - 50-60%'),
        ('medium', 'Medium - 60-75%'),
        ('high', 'High - 75-85%'),
        ('very_high', 'Very High - 85%+'),
    )

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('won', 'Won'),
        ('lost', 'Lost'),
        ('void', 'Void'),
    )

    match = models.ForeignKey(
        'teams.Match',
        on_delete=models.CASCADE,
        related_name='predictions'
    )
    prediction_type = models.CharField(
        max_length=20,
        choices=PREDICTION_TYPES
    )
    confidence = models.CharField(
        max_length=20,
        choices=CONFIDENCE_LEVELS
    )
    odds = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(1.0)]
    )
    analysis = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )
    is_premium = models.BooleanField(default=False)
    created_by = models.ForeignKey(
        'users.CustomUser',
        on_delete=models.SET_NULL,
        null=True,
        related_name='predictions'
    )
    views_count = models.IntegerField(default=0)
    likes_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Prediction")
        verbose_name_plural = _("Predictions")
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['match', 'status']),
            models.Index(fields=['is_premium', '-created_at']),
            models.Index(fields=['-created_at']),
        ]

    def __str__(self):
        return f"{self.match} - {self.prediction_type}"


class PredictionLike(models.Model):
    """Users liking predictions"""

    user = models.ForeignKey(
        'users.CustomUser',
        on_delete=models.CASCADE,
        related_name='liked_predictions'
    )
    prediction = models.ForeignKey(
        Prediction,
        on_delete=models.CASCADE,
        related_name='likes'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Prediction Like")
        verbose_name_plural = _("Prediction Likes")
        unique_together = ['user', 'prediction']

    def __str__(self):
        return f"{self.user.username} liked {self.prediction}"


class Comment(models.Model):
    """Comments on predictions"""

    prediction = models.ForeignKey(
        Prediction,
        on_delete=models.CASCADE,
        related_name='comments'
    )
    user = models.ForeignKey(
        'users.CustomUser',
        on_delete=models.CASCADE,
        related_name='comments'
    )
    text = models.TextField()
    is_admin_response = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Comment")
        verbose_name_plural = _("Comments")
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} on {self.prediction}"

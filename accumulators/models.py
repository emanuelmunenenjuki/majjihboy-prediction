from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator


class Accumulator(models.Model):
    """Accumulator bets combining multiple predictions"""

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('won', 'Won'),
        ('lost', 'Lost'),
        ('partially_won', 'Partially Won'),
        ('void', 'Void'),
    )

    name = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )
    description = models.TextField(blank=True, null=True)
    predictions = models.ManyToManyField(
        'predictions.Prediction',
        related_name='accumulators'
    )
    total_odds = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(1.0)]
    )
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
        related_name='accumulators'
    )
    views_count = models.IntegerField(default=0)
    likes_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Accumulator")
        verbose_name_plural = _("Accumulators")
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status', '-created_at']),
            models.Index(fields=['is_premium', '-created_at']),
        ]

    def __str__(self):
        return f"{self.name or 'Accumulator'} - {self.total_odds}"

    @property
    def prediction_count(self):
        """Get number of predictions in accumulator"""
        return self.predictions.count()

    def calculate_status(self):
        """Calculate overall accumulator status based on predictions"""
        predictions = self.predictions.all()
        if not predictions.exists():
            return 'pending'

        won_count = predictions.filter(status='won').count()
        lost_count = predictions.filter(status='lost').count()
        total_count = predictions.count()

        if lost_count > 0:
            return 'lost'
        elif won_count == total_count:
            return 'won'
        elif won_count > 0:
            return 'partially_won'
        else:
            return 'pending'


class AccumulatorLike(models.Model):
    """Users liking accumulators"""

    user = models.ForeignKey(
        'users.CustomUser',
        on_delete=models.CASCADE,
        related_name='liked_accumulators'
    )
    accumulator = models.ForeignKey(
        Accumulator,
        on_delete=models.CASCADE,
        related_name='likes'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("Accumulator Like")
        verbose_name_plural = _("Accumulator Likes")
        unique_together = ['user', 'accumulator']

    def __str__(self):
        return f"{self.user.username} liked {self.accumulator}"

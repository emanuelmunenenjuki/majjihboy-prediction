from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _
import secrets
import string


class CustomUser(AbstractUser):
    """Custom user model with additional fields for the prediction platform"""

    ACCOUNT_TYPES = (
        ('free', 'Free'),
        ('premium', 'Premium'),
    )

    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    account_type = models.CharField(
        max_length=10,
        choices=ACCOUNT_TYPES,
        default='free'
    )
    is_verified = models.BooleanField(default=False)
    verification_code = models.CharField(max_length=6, blank=True, null=True)
    verification_code_expires = models.DateTimeField(blank=True, null=True)
    profile_image = models.ImageField(
        upload_to='profiles/',
        blank=True,
        null=True
    )
    bio = models.TextField(blank=True, null=True)
    premium_expires_at = models.DateTimeField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("User")
        verbose_name_plural = _("Users")
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.username} ({self.account_type})"

    def generate_verification_code(self):
        """Generate a 6-digit verification code"""
        code = ''.join(secrets.choice(string.digits) for _ in range(6))
        self.verification_code = code
        return code

    def is_premium(self):
        """Check if user has active premium subscription"""
        if self.account_type == 'premium' and self.premium_expires_at:
            from django.utils import timezone
            return timezone.now() < self.premium_expires_at
        return False


class UserActivityLog(models.Model):
    """Track user activity for analytics"""

    ACTIVITY_TYPES = (
        ('login', 'Login'),
        ('logout', 'Logout'),
        ('view_prediction', 'View Prediction'),
        ('purchase_premium', 'Purchase Premium'),
        ('contact_support', 'Contact Support'),
    )

    user = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='activity_logs'
    )
    activity_type = models.CharField(
        max_length=20,
        choices=ACTIVITY_TYPES
    )
    description = models.TextField(blank=True, null=True)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("User Activity Log")
        verbose_name_plural = _("User Activity Logs")
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', '-created_at']),
        ]

    def __str__(self):
        return f"{self.user.username} - {self.activity_type}"


class PremiumCode(models.Model):
    """Codes for premium subscription activation"""

    STATUS_CHOICES = (
        ('active', 'Active'),
        ('used', 'Used'),
        ('expired', 'Expired'),
    )

    code = models.CharField(
        max_length=20,
        unique=True,
        db_index=True
    )
    duration_days = models.IntegerField(default=30)
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='active'
    )
    used_by = models.ForeignKey(
        CustomUser,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='used_premium_codes'
    )
    used_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        verbose_name = _("Premium Code")
        verbose_name_plural = _("Premium Codes")
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.code} - {self.status}"

    @staticmethod
    def generate_code():
        """Generate a random premium code"""
        import random
        import string
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=12))



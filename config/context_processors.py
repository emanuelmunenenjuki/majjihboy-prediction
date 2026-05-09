from django.conf import settings


def whatsapp_context(request):
    """Add WhatsApp number to template context"""
    return {
        'whatsapp_number': getattr(settings, 'WHATSAPP_BUSINESS_PHONE_NUMBER', '+234XXXXXXXXXX')
    }


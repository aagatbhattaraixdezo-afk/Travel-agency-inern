"""
TravelHub Configuration File
Customize your website settings here
"""

# Website Settings
SITE_NAME = "TravelHub"
SITE_TAGLINE = "Explore the Mountains of Nepal"
SITE_DESCRIPTION = "Your trusted travel partner for exploring the beautiful mountains of Nepal"

# Contact Information
CONTACT_EMAIL = "info@travelhub.com"
CONTACT_PHONE = "+977-1-4123456"
CONTACT_PHONE_MOBILE = "+977-9841234567"
CONTACT_ADDRESS = "Kathmandu, Nepal"
CONTACT_DISTRICT = "Kathmandu Valley"

# Business Hours
BUSINESS_HOURS = {
    'Monday': '9:00 AM - 6:00 PM',
    'Tuesday': '9:00 AM - 6:00 PM',
    'Wednesday': '9:00 AM - 6:00 PM',
    'Thursday': '9:00 AM - 6:00 PM',
    'Friday': '9:00 AM - 6:00 PM',
    'Saturday': '10:00 AM - 4:00 PM',
    'Sunday': 'Closed',
}

# Social Media
SOCIAL_MEDIA = {
    'facebook': 'https://facebook.com/travelhub',
    'instagram': 'https://instagram.com/travelhub',
    'twitter': 'https://twitter.com/travelhub',
}

# Color Scheme (Hex codes)
COLORS = {
    'primary': '#2563eb',
    'primary_dark': '#1d4ed8',
    'primary_light': '#3b82f6',
    'secondary': '#0ea5e9',
    'accent': '#06b6d4',
    'success': '#10b981',
    'warning': '#f59e0b',
    'danger': '#ef4444',
}

# Pagination
ITEMS_PER_PAGE = 12

# Booking Settings
DEFAULT_TRAVELERS = 1
VEHICLE_RENTAL_DAYS = 3

# Email Settings (Update for production)
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'  # Development
# EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'  # Production
# EMAIL_HOST = 'smtp.gmail.com'
# EMAIL_PORT = 587
# EMAIL_USE_TLS = True
# EMAIL_HOST_USER = 'your-email@gmail.com'
# EMAIL_HOST_PASSWORD = 'your-password'

# Logging (Optional)
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'INFO',
    },
}

from django.conf import settings


def get_setting(name, default=None):
    guardian_settings = getattr(settings, "DRF_GUARDIAN", {})
    return guardian_settings.get(name, default)


LOGIN_FIELD = get_setting("LOGIN_FIELD", "email")
PASSWORD_FIELD = get_setting("PASSWORD_FIELD", "password")
MIN_PASSWORD_LENGTH = get_setting("MIN_PASSWORD_LENGTH", 8)

ACCESS_TOKEN_LIFETIME = get_setting("ACCESS_TOKEN_LIFETIME", 15)
REFRESH_TOKEN_LIFETIME = get_setting("REFRESH_TOKEN_LIFETIME", 7)
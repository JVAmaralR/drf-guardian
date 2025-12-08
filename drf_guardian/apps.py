from django.apps import AppConfig


class DrfGuardianConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "drf_guardian"
    verbose_name = "DRF Guardian Authentication"

    def ready(self):
        """Import signals when app is ready"""
        pass
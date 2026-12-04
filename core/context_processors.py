from django.conf import settings


def app_info(request):
    """Название и версия системы доступны на всех страницах."""
    return {
        "app_name": settings.APP_NAME,
        "app_version": settings.APP_VERSION,
    }

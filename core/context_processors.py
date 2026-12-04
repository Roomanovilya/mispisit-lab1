from django.conf import settings


def app_info(request):
    """Название, версия и число непрочитанных уведомлений для шапки."""
    unread = 0
    try:
        from .models import Event

        unread = Event.objects.filter(status=Event.STATUS_NEW).count()
    except Exception:
        unread = 0

    return {
        "app_name": settings.APP_NAME,
        "app_version": settings.APP_VERSION,
        "unread_events": unread,
    }

from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Event, Ticket

MIN_TITLE_LENGTH = 5


def index(request):
    """Главный экран версии 0.0.5."""
    tickets = Ticket.objects.all()
    return render(request, "core/index.html", {
        "total": tickets.count(),
        "new_count": tickets.filter(status="Новая").count(),
        "last_ticket": tickets.first(),
        "last_event": Event.objects.first(),
    })


def ticket_list(request):
    """Функция 1: список заявок из базы."""
    tickets = Ticket.objects.all()
    return render(request, "core/ticket_list.html", {"tickets": tickets})


def ticket_detail(request, ticket_id):
    """Функция 2: карточка заявки; отсутствие записи — страница отказа."""
    try:
        ticket = Ticket.objects.get(id=ticket_id)
    except Ticket.DoesNotExist:
        return render(request, "core/error.html", {
            "error_code": "404",
            "error_title": "Заявка не найдена",
            "error_message": f"Заявки с номером {ticket_id} нет в базе.",
        }, status=404)
    return render(request, "core/ticket_detail.html", {"ticket": ticket})


def ticket_create(request):
    """Функция 3: форма создания заявки; создаёт событие-уведомление."""
    form_data = {"title": "", "description": "", "priority": "Обычный"}
    error = None

    if request.method == "POST":
        form_data = {
            "title": request.POST.get("title", "").strip(),
            "description": request.POST.get("description", "").strip(),
            "priority": request.POST.get("priority", "Обычный").strip() or "Обычный",
        }

        if not form_data["title"]:
            error = "Тема не может быть пустой."
        elif len(form_data["title"]) < MIN_TITLE_LENGTH:
            error = f"Тема должна содержать минимум {MIN_TITLE_LENGTH} символов."
        elif form_data["priority"] not in dict(Ticket.PRIORITY_CHOICES):
            error = "Выберите приоритет из списка."
        else:
            ticket = Ticket.objects.create(
                title=form_data["title"],
                description=form_data["description"],
                priority=form_data["priority"],
            )
            Event.objects.create(
                ticket=ticket,
                message=f"Создана заявка №{ticket.id} «{ticket.title}»",
            )
            return redirect("ticket_list")

    return render(request, "core/ticket_form.html", {
        "error": error,
        "form_data": form_data,
    })


def event_list(request):
    """Новый экран 0.0.5: уведомления о событиях системы."""
    events = Event.objects.select_related("ticket").all()
    return render(request, "core/events.html", {
        "events": events,
        "unread": events.filter(status=Event.STATUS_NEW).count(),
    })


@require_POST
def event_mark_read(request, event_id):
    """Отметить уведомление прочитанным."""
    event = get_object_or_404(Event, id=event_id)
    event.status = Event.STATUS_READ
    event.save(update_fields=["status"])
    return redirect("event_list")

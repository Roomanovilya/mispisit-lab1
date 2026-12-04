from django.shortcuts import redirect, render

from .models import Ticket

MIN_TITLE_LENGTH = 5


def index(request):
    """Главный экран версии 0.0.4: описание системы и переходы к функциям."""
    tickets = Ticket.objects.all()
    return render(request, "core/index.html", {
        "total": tickets.count(),
        "new_count": tickets.filter(status="Новая").count(),
        "last_ticket": tickets.first(),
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
    """Функция 3: форма создания заявки с проверкой темы."""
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
            Ticket.objects.create(
                title=form_data["title"],
                description=form_data["description"],
                priority=form_data["priority"],
            )
            return redirect("ticket_list")

    return render(request, "core/ticket_form.html", {
        "error": error,
        "form_data": form_data,
    })

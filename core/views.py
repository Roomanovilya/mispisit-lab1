from django.shortcuts import render, redirect
from .models import Ticket

def index(request):
    return render(request, "core/index.html")

def ticket_list(request):
    tickets = Ticket.objects.all().order_by('-created_at')
    return render(request, "core/ticket_list.html", {"tickets": tickets})

def ticket_detail(request, ticket_id):
    try:
        ticket = Ticket.objects.get(id=ticket_id)
        return render(request, "core/ticket_detail.html", {"ticket": ticket})
    except Ticket.DoesNotExist:
        return render(request, "core/error.html", {
            "error_title": "Заявка не найдена",
            "error_message": f"Заявки с ID {ticket_id} не существует."
        })

def ticket_create(request):
    error = None
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()
        priority = request.POST.get("priority", "Обычный")

        if not title:
            error = "Заявка не создана: тема не может быть пустой."
        elif len(title) < 5:
            error = "Заявка не создана: тема должна содержать минимум 5 символов."
        else:
            Ticket.objects.create(title=title, description=description, priority=priority)
            return redirect("ticket_list")

    return render(request, "core/ticket_form.html", {"error": error})

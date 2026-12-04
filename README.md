# Computer Helper — система удалённой технической поддержки

Лабораторная работа №5 по дисциплине «Методы и средства проектирования
информационных систем». Версия `0.0.5`: в оформленный интерфейс добавлены
уведомления о событиях. Данные по-прежнему хранятся в PostgreSQL.

## Запуск

Репозиторий: https://github.com/Roomanovilya/mispisit-lab1
Ветка: lab5
Pull Request: https://github.com/Roomanovilya/mispisit-lab1/pull/5
Образ: romanovilya/mispisit-lab1:0.0.5

git clone -b lab5 https://github.com/Roomanovilya/mispisit-lab1
cd mispisit-lab1
docker compose up -d

После запуска открыть в браузере: http://localhost:8080

## Экраны версии 0.0.5

- `/` — главная: версия, статистика, последнее событие и переходы;
- `/tickets` — список заявок из базы;
- `/tickets/new` — форма создания заявки (создаёт событие-уведомление);
- `/tickets/<id>` — карточка заявки;
- `/notifications` — уведомления: что произошло, с какой заявкой и когда;
- `/tickets/999999` — страница отказа.

## Событие

Новая таблица `core_event`: `kind` (что произошло), `ticket` (какая запись),
`message` (текст уведомления), `status` (`новое` / `прочитано`), `created_at`.
Строка появляется при создании заявки и видна на экране «Уведомления».

## Структура

- `config/` — настройки Django
- `core/models.py` — заявка и событие (ORM)
- `core/views.py` — обработчики функций и уведомлений
- `core/templates/core/` — HTML-шаблоны страниц
- `core/static/core/` — собственный CSS (site.css), файл лежит в образе
- `core/migrations/` — миграции схемы
- `docker-compose.yml` — приложение и база PostgreSQL


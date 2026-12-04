# Computer Helper — система удалённой технической поддержки

Лабораторная работа №4 по дисциплине «Методы и средства проектирования
информационных систем». Версия `0.0.4`: оформленный веб-интерфейс трёх функций
работ №2–3 на Django Templates и собственном файле стилей site.css. Данные
по-прежнему хранятся в PostgreSQL.

## Запуск

Репозиторий: https://github.com/Roomanovilya/mispisit-lab1
Ветка: lab4
Pull Request: https://github.com/Roomanovilya/mispisit-lab1/pull/4
Образ: romanovilya/mispisit-lab1:0.0.4

git clone -b lab4 https://github.com/Roomanovilya/mispisit-lab1
cd mispisit-lab1
docker compose up -d

После запуска открыть в браузере: http://localhost:8080

## Экраны версии 0.0.4

- `/` — главная: версия, статистика и переходы к функциям;
- `/tickets` — список заявок из базы (пустое состояние и таблица);
- `/tickets/new` — форма создания заявки с проверкой темы;
- `/tickets/<id>` — карточка заявки;
- `/tickets/999999` — страница отказа (заявки с таким номером нет).

## Структура

- `config/` — настройки Django
- `core/models.py` — модель заявки (ORM)
- `core/views.py` — обработчики трёх функций
- `core/templates/core/` — HTML-шаблоны страниц
- `core/static/core/` — собственный CSS (site.css), файл лежит в образе
- `core/migrations/` — миграции схемы
- `docker-compose.yml` — приложение и база PostgreSQL

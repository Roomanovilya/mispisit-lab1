# Computer Helper — система удалённой технической поддержки

Лабораторная работа №3 по дисциплине «Методы и средства проектирования
информационных систем». Реализовано постоянное хранение данных в PostgreSQL.
Приложение и база данных запускаются вместе через Docker Compose.

## Запуск

Репозиторий: https://github.com/Roomanovilya/mispisit-lab1
Ветка: lab3
Pull Request: https://github.com/Roomanovilya/mispisit-lab1/pull/3
Образ: romanovilya/mispisit-lab1:0.0.3
Страница образа: https://hub.docker.com/r/romanovilya/mispisit-lab1

git clone -b lab3 https://github.com/Roomanovilya/mispisit-lab1
cd mispisit-lab1
docker compose up -d

После запуска открыть в браузере: http://localhost:8080

## Структура

- `config/` — настройки Django
- `core/models.py` — модель заявки (ORM)
- `core/views.py` — обработчики (3 функции)
- `core/templates/core/` — HTML-шаблоны
- `core/migrations/` — миграция схемы заявки
- `docker-compose.yml` — описание приложения и базы данных

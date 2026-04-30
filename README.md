# ИТК Алматы — Аналитика социальных сетей

Django-проект: аналитическая панель для мониторинга репутации ИТК Алматы в Instagram и 2GIS.

## Быстрый старт

```bash
pip install django

python manage.py migrate
python manage.py seed_data       # загрузить демо-данные
python manage.py createsuperuser # создать администратора
python manage.py runserver
```

Откройте: http://127.0.0.1:8000/
Админ-панель: http://127.0.0.1:8000/admin/

## Структура проекта

```
itk_analytics/
├── dashboard/
│   ├── models.py          # Review, InstagramPost, Competitor, MonthlyStats
│   ├── views.py           # Dashboard + JSON API
│   ├── urls.py
│   ├── admin.py
│   ├── templates/dashboard/index.html
│   └── management/commands/seed_data.py
└── itk_analytics/
    ├── settings.py
    └── urls.py
```

## API Endpoints

| URL | Описание |
|-----|----------|
| `/api/overview/` | Тональность, источники, динамика по месяцам |
| `/api/positive/` | Категории и список позитивных отзывов |
| `/api/negative/` | Категории и список негативных отзывов |
| `/api/compare/` | Данные конкурентов |
| `/api/instagram/` | Посты и статистика Instagram |

## Разделы дашборда

1. **Обзор** — KPI, динамика, тональность, источники
2. **Позитивные отзывы** — категории, рейтинги, карточки
3. **Негативные отзывы** — жалобы, статус ответов, карточки
4. **Сравнение** — радар, рейтинги, подписчики конкурентов
5. **Instagram** — охват, вовлечённость, топ-публикации
6. **Рекомендации** — 10 конкретных действий с приоритетами

## Подключение реальных данных

- **2GIS API**: https://api.2gis.com/2.0/reviews
- **Instagram Graph API**: https://graph.instagram.com/

Замените демо-данные в `seed_data.py` или добавьте периодические задачи через `django-celery-beat`.

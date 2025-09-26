# Blog API с комментариями

## Описание
Простой REST API для работы с постами и комментариями.

- Любой пользователь может оставлять комментарии (авторизованный или анонимный).  
- Все комментарии можно просматривать без авторизации.  

---

## Требования
- Python 3.10+
- Django 5.2+
- Django REST Framework

---

## Установка и запуск

### 1. Клонировать репозиторий
```bash
git clone <URL_репозитория>
cd <папка_проекта>


Создать виртуальное окружение
python -m venv venv


Активировать виртуальное окружение

Windows:

venv\Scripts\activate


Linux / MacOS:

source venv/bin/activate


Применить миграции
python manage.py makemigrations
python manage.py migrate


Создать суперпользователя (для админки)
python manage.py createsuperuser

Запустить сервер разработки
python manage.py runserver
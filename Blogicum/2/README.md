# Блогикум. Часть 2. Публикации в базе данных

Модели, миграции, админка и выборка публикаций через Django ORM.

## Локальный запуск на macOS и Linux

Откройте терминал в папке `Blogicum/2`. Понадобится Python 3.12.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(50))')"
python blogicum/manage.py migrate
python blogicum/manage.py loaddata db.json
python blogicum/manage.py runserver
```

Откройте [главную страницу](http://127.0.0.1:8000/). Остановить сервер можно сочетанием Ctrl+C.

Настройки предназначены для разработки. Без переменной `DJANGO_SECRET_KEY` ключ генерируется при каждом запуске, поэтому после перезапуска может потребоваться повторный вход.

## Проверка

```bash
python blogicum/manage.py check
python -m pytest
```

В демонстрационных данных у авторов отключён вход по паролю. Для доступа к админке создайте свою учётную запись командой `python blogicum/manage.py createsuperuser`.

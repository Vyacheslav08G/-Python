# Блогикум. Часть 1. Страницы блога

Маршруты, шаблоны и страницы публикаций на данных из списка.

## Локальный запуск на macOS и Linux

Откройте терминал в папке `Blogicum/1`. Понадобится Python 3.12.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(50))')"
python blogicum/manage.py migrate
python blogicum/manage.py runserver
```

Откройте [главную страницу](http://127.0.0.1:8000/). Остановить сервер можно сочетанием Ctrl+C.

Настройки предназначены для разработки. Без переменной `DJANGO_SECRET_KEY` ключ генерируется при каждом запуске, поэтому после перезапуска может потребоваться повторный вход.

## Проверка

```bash
python blogicum/manage.py check
python -m pytest
```

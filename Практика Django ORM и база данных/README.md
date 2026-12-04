# Практика Django ORM и база данных

Электронная библиотека. Вариант 32411, учебный логин student_43.

## Задания
1. Книги Горького — 8.
2. Пять поздних книг, год DESC, ID ASC.
3. Наличие поэм, включая нулевой остаток.
4. Книги строго до 1850 года — 14.
5. Любимые книги — ID 7, 13, 19.

## Запуск

В каталоге проекта:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp -n .env.example .env
```

Укажите индивидуальный пароль в .env. Не публикуйте его. Миграции не нужны.

```bash
python tasks.py --check
python tasks.py --books 7 13 19
```

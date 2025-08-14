# SPD Diplom — Backend социальной сети

## 📋 Описание проекта
Backend-приложение социальной сети для обмена фотографиями. Реализовано с использованием Django и Django REST Framework.

### Основной функционал:
- Регистрация и авторизация пользователей по токену
- Создание, редактирование и удаление публикаций с изображениями
- Комментирование постов
- Система лайков

---

## 🚀 Запуск проекта

### 1. Клонирование репозитория
```bash
git clone https://github.com/username/spd_diplom.git
cd spd_diplom/social_network
```

### 2. Создание виртуального окружения
```bash
python -m venv .venv
source .venv/bin/activate  # для Mac/Linux
.venv\Scripts\activate   # для Windows
```

### 3. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 4. Настройка переменных окружения
В корне проекта создайте файл `.env`:
```env
SECRET_KEY=секретный_ключ_django
DB_NAME=имя_бд
DB_USER=пользователь_бд
DB_PASSWORD=пароль_бд
DB_HOST=localhost
DB_PORT=5432
```

### 5. Настройка PostgreSQL
В psql создайте базу данных и пользователя:
```sql
CREATE DATABASE имя_бд;
CREATE USER пользователь_бд WITH PASSWORD 'пароль_бд';
ALTER ROLE пользователь_бд SET client_encoding TO 'utf8';
ALTER ROLE пользователь_бд SET default_transaction_isolation TO 'read committed';
ALTER ROLE пользователь_бд SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE имя_бд TO пользователь_бд;
```

### 6. Применение миграций
```bash
python manage.py makemigrations
python manage.py migrate
```

💡 Если возникла ошибка при миграции, удалите файлы миграций `posts/migrations/0*.py` и повторите команду.

### 7. Создание суперпользователя
```bash
python manage.py createsuperuser
```
Если возникнет ошибка `username already exists`, введите другое имя пользователя.

### 8. Запуск сервера
```bash
python manage.py runserver
```

---

## 🌐 Основные адреса:
- Админка: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
- API: [http://127.0.0.1:8000/api/posts/](http://127.0.0.1:8000/api/posts/)

---

## 📌 Эндпоинты API

| 📌 Описание                     | URL                      | Метод         | Авторизация      | Тело запроса / Комментарии                   |
| ------------------------------- | ------------------------ | ------------- | ---------------- | -------------------------------------------- |
| 🔑 Получить токен               | `/api/token/`            | `POST`        | ❌                | `{ "username": "user", "password": "pass" }` |
| 📋 Список постов                | `/api/posts/`            | `GET`         | ❌                |                                              |
| ➕ Создать пост                  | `/api/posts/`            | `POST`        | ✅                | `multipart/form-data`: `text`, `image`       |
| 🔍 Получить пост по id          | `/api/posts/1/`          | `GET`         | ❌                |                                              |
| 📝 Обновить пост                | `/api/posts/1/`          | `PUT`/`PATCH` | ✅ (только автор) |                                              |
| ❌ Удалить пост                  | `/api/posts/1/`          | `DELETE`      | ✅ (только автор) |                                              |
| ❤️ Поставить лайк               | `/api/posts/1/like/`     | `POST`        | ✅                | `Authorization: Token ...`                   |
| 💬 Получить комментарии к посту | `/api/posts/1/comments/` | `GET`         | ❌                |                                              |
| 💬 Добавить комментарий к посту | `/api/posts/1/comments/` | `POST`        | ✅                | `{ "text": "Комментарий..." }`               |

---

## ⚠️ Обработка ошибок

1. **Миграции**  
   Если при миграции возникает ошибка:
   - Удалите все миграции в `posts/migrations/`
   - Выполните `python manage.py makemigrations` и `python manage.py migrate`

2. **Суперпользователь**
   - Если появляется `username already exists` → выберите другое имя.
   - Если ошибка валидации пароля → используйте пароль длиной от 8 символов с цифрами и буквами.

3. **Авторизация**
   - Для запросов, требующих токен, используйте заголовок:
     ```
     Authorization: Token ваш_токен
     ```

---

## 🛠 Технологии
- Python 3.12+
- Django 5.2
- Django REST Framework
- PostgreSQL
- Pillow

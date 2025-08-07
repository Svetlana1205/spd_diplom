
# 📘 Документация и инструкция по запуску проекта "SPD Diplom"

## 📋 Описание проекта

Проект представляет собой backend-приложение социальной сети для обмена фотографиями. Реализован с использованием Django и Django REST Framework.

Основной функционал:
- Регистрация и авторизация пользователей по токену (rest_framework.authtoken)
- Создание, редактирование и удаление публикаций с изображениями
- Комментирование постов
- Система лайков

---

## 🚀 Инструкция по запуску проекта

1. 📥 Клонируйте репозиторий:
```bash
git clone https://github.com/Svetlana1205/spd_diplom.git
cd spd_diplom
```

2. 📦 Установите зависимости:
```bash
pip install -r requirements.txt
```

3. ⚙️ Выполните миграции:
```bash
python manage.py makemigrations
python manage.py migrate
```

4. 👤 Создайте суперпользователя:
```bash
python manage.py createsuperuser
```

5. ▶️ Запустите сервер:
```bash
python manage.py runserver
```

6. 🌐 Откройте в браузере:
- Админка: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
- API: [http://127.0.0.1:8000/api/posts/](http://127.0.0.1:8000/api/posts/)

---

## 📌 Описание API

| 📌 Описание                     | URL                      | Метод         | Авторизация      | Тело запроса / Комментарии                   |
| ------------------------------- | ------------------------ | ------------- | ---------------- | -------------------------------------------- |
| 🔑 Получить токен               | `/auth/token/login/`     | `POST`        | ❌                | `{ "username": "user", "password": "pass" }` |
| 📋 Список постов                | `/api/posts/`            | `GET`         | ❌                |                                              |
| ➕ Создать пост                  | `/api/posts/`            | `POST`        | ✅                | `multipart/form-data`: `text`, `image`       |
| 🔍 Получить пост по id          | `/api/posts/1/`          | `GET`         | ❌                |                                              |
| 📝 Обновить пост                | `/api/posts/1/`          | `PUT`/`PATCH` | ✅ (только автор) |                                              |
| ❌ Удалить пост                 | `/api/posts/1/`          | `DELETE`      | ✅ (только автор) |                                              |
| ❤️ Поставить лайк              | `/api/posts/1/like/`     | `POST`        | ✅                | `Authorization: Token ...`                   |
| 💬 Получить комментарии к посту | `/api/posts/1/comments/` | `GET`         | ❌                |                                              |
| 💬 Добавить комментарий к посту | `/api/posts/1/comments/` | `POST`        | ✅                | `{ "text": "Комментарий..." }`               |

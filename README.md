# 📦 Ads REST API (aiohttp + PostgreSQL + JWT + Docker)

REST API для сайта объявлений, реализованный на **aiohttp** с использованием **PostgreSQL**, **SQLAlchemy Async**, **JWT-аутентификации** и **Docker**.

---

## 🚀 Возможности

### Работа с пользователями

* 👤 регистрация пользователя
* 🔐 авторизация пользователя
* 🎫 получение JWT-токена

### Работа с объявлениями

* ➕ создание объявления (только для авторизованных пользователей)
* 📥 получение объявления по ID
* ✏️ редактирование объявления (только владельцем)
* ❌ удаление объявления (только владельцем)

---

## 🧱 Стек технологий

* Python 3.12
* aiohttp
* SQLAlchemy 2.0 (Async ORM)
* asyncpg
* PostgreSQL
* bcrypt
* PyJWT
* Docker
* Docker Compose

---

## 📁 Структура проекта

```text
.
├── app.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## ⚙️ Запуск проекта

### 1. Клонировать репозиторий

```bash
git clone <repo_url>
cd <project_folder>
```

### 2. Запустить контейнеры

```bash
docker-compose up --build
```

### 3. API будет доступно по адресу

```text
http://localhost:5000
```

---

## 🗄️ База данных

### Таблица пользователей

| Поле          | Описание                   |
| ------------- | -------------------------- |
| id            | идентификатор пользователя |
| email         | адрес электронной почты    |
| password_hash | хэш пароля                 |

### Таблица объявлений

| Поле        | Описание                 |
| ----------- | ------------------------ |
| id          | идентификатор объявления |
| title       | заголовок                |
| description | описание                 |
| created_at  | дата создания            |
| owner_id    | владелец объявления      |

---

# 🔐 Аутентификация

Для защищённых методов необходимо передавать JWT-токен:

```http
Authorization: Bearer <token>
```

---

## 👤 Регистрация пользователя

### POST /users

#### Тело запроса

```json
{
  "email": "user@mail.com",
  "password": "123456"
}
```

#### Ответ

```json
{
  "status": "user created"
}
```

---

## 🔐 Авторизация

### POST /login

#### Тело запроса

```json
{
  "email": "user@mail.com",
  "password": "123456"
}
```

#### Ответ

```json
{
  "token": "eyJhbGciOiJIUzI1Ni..."
}
```

---

## 📌 API объявлений

### ➕ Создать объявление

**POST** `/ads`

Требуется JWT-токен.

#### Тело запроса

```json
{
  "title": "Продам ноутбук",
  "description": "Отличное состояние"
}
```

#### Ответ

```json
{
  "id": 1,
  "title": "Продам ноутбук",
  "description": "Отличное состояние",
  "created_at": "2026-06-08T15:00:00",
  "owner_id": 1
}
```

---

### 📥 Получить объявление

**GET** `/ads/{id}`

#### Ответ

```json
{
  "id": 1,
  "title": "Продам ноутбук",
  "description": "Отличное состояние",
  "created_at": "2026-06-08T15:00:00",
  "owner_id": 1
}
```

---

### ✏️ Обновить объявление

**PUT** `/ads/{id}`

Требуется JWT-токен владельца объявления.

#### Тело запроса

```json
{
  "title": "Новый заголовок"
}
```

---

### ❌ Удалить объявление

**DELETE** `/ads/{id}`

Требуется JWT-токен владельца объявления.

#### Ответ

```json
{
  "message": "Ad deleted"
}
```

---

# 🧪 Проверка работы API

## 1. Регистрация пользователя

```bash
curl -X POST http://localhost:5000/users \
-H "Content-Type: application/json" \
-d '{
  "email":"user@mail.com",
  "password":"123456"
}'
```

Ответ:

```json
{
  "status": "user created"
}
```

---

## 2. Авторизация

```bash
curl -X POST http://localhost:5000/login \
-H "Content-Type: application/json" \
-d '{
  "email":"user@mail.com",
  "password":"123456"
}'
```

Ответ:

```json
{
  "token":"eyJhbGciOiJIUzI1Ni..."
}
```

Сохраните полученный токен:

```bash
TOKEN=eyJhbGciOiJIUzI1Ni...
```

---

## 3. Создание объявления

```bash
curl -X POST http://localhost:5000/ads \
-H "Authorization: Bearer $TOKEN" \
-H "Content-Type: application/json" \
-d '{
  "title":"Продам велосипед",
  "description":"Почти новый"
}'
```

---

## 4. Получение объявления

```bash
curl http://localhost:5000/ads/1
```

---

## 5. Обновление объявления

```bash
curl -X PUT http://localhost:5000/ads/1 \
-H "Authorization: Bearer $TOKEN" \
-H "Content-Type: application/json" \
-d '{
  "title":"Продам горный велосипед"
}'
```

---

## 6. Проверка изменений

```bash
curl http://localhost:5000/ads/1
```

---

## 7. Удаление объявления

```bash
curl -X DELETE http://localhost:5000/ads/1 \
-H "Authorization: Bearer $TOKEN"
```

---

## 8. Проверка удаления

```bash
curl http://localhost:5000/ads/1
```

Ожидаемый ответ:

```json
{
  "error": "Ad not found"
}
```

---

## ⚠️ Особенности реализации

* Используется асинхронный веб-фреймворк **aiohttp**
* Работа с PostgreSQL осуществляется через **SQLAlchemy Async**
* Пароли хранятся в виде bcrypt-хэшей
* Аутентификация реализована через JWT
* Создавать объявления могут только авторизованные пользователи
* Изменять и удалять объявления может только владелец
* Используется SQLAlchemy ORM
* Таблицы создаются автоматически при запуске приложения
* Реализовано ожидание готовности PostgreSQL перед запуском приложения
* Проект полностью контейнеризирован с помощью Docker

---

## 🎓 Домашнее задание

Проект выполнен в рамках домашнего задания по теме **Aiohttp** 
курса **«Python в веб-разработке»**.

---

## 🧠 Автор

**Гусев Павел**

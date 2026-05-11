# 📦 Ads REST API (Flask + PostgreSQL + Docker)

REST API для сайта объявлений, реализованный на Flask с использованием PostgreSQL и Docker.

---

## 🚀 Возможности

API поддерживает полный CRUD для объявлений:

- ➕ создание объявления
- 📥 получение объявления по ID
- ✏️ обновление объявления
- ❌ удаление объявления

---

## 🧱 Стек технологий

- Python 3.10
- Flask
- Flask-SQLAlchemy
- PostgreSQL
- Docker / Docker Compose

---

## 📁 Структура проекта

```

.
├── app.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md

````

---

## ⚙️ Запуск проекта

### 1. Клонировать репозиторий

```bash
git clone <repo_url>
cd <project_folder>
````

---

### 2. Запуск через Docker

```bash
docker-compose up --build
```

---

### 3. API будет доступно

```
http://localhost:5000
```

---

## 🗄️ База данных

PostgreSQL запускается в Docker:

* DB: `ads_db`
* User: `ads_user`
* Password: `ads_password`
* Host (внутри Docker): `db`
* Port: `5432`

---

## 📌 API Endpoints

---

### ➕ Создать объявление

**POST** `/ads`

```json
{
  "title": "Заголовок",
  "description": "Описание",
  "owner": "Владелец"
}
```

**Ответ:**

```json
{
  "id": 1,
  "title": "Заголовок",
  "description": "Описание",
  "created_at": "2026-05-12T12:00:00",
  "owner": "Владелец"
}
```

---

### 📥 Получить объявление

**GET** `/ads/<id>`

**Ответ:**

```json
{
  "id": 1,
  "title": "Заголовок",
  "description": "Описание",
  "created_at": "...",
  "owner": "Владелец"
}
```

---

### ✏️ Обновить объявление

**PUT** `/ads/<id>`

```json
{
  "title": "Новый заголовок"
}
```

---

### ❌ Удалить объявление

**DELETE** `/ads/<id>`

**Ответ:**

```json
{
  "message": "Ad deleted"
}
```

---

## 🐳 Docker команды

### Запуск

```bash
docker-compose up --build
```

### Остановка

```bash
docker-compose down
```

### Полная очистка (включая БД)

```bash
docker-compose down -v
```

---

## ⚠️ Особенности реализации

* База данных автоматически создаётся при старте приложения
* Flask запускается внутри Docker-контейнера
* Подключение к PostgreSQL через сервис `db`
* Используется SQLAlchemy ORM

---

## 🧠 Автор

Гусев Павел

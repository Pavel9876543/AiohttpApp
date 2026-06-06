# 📦 Ads REST API (aiohttp + PostgreSQL + Docker)

REST API для сайта объявлений, реализованный на **aiohttp** с использованием **PostgreSQL**, **SQLAlchemy Async** и **Docker**.

---

## 🚀 Возможности

API поддерживает полный CRUD для объявлений:

* ➕ создание объявления
* 📥 получение объявления по ID
* ✏️ обновление объявления
* ❌ удаление объявления

---

## 🧱 Стек технологий

* Python 3.12
* aiohttp
* SQLAlchemy 2.0 (Async ORM)
* asyncpg
* PostgreSQL
* Docker / Docker Compose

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

---

### 2. Запустить контейнеры

```bash
docker-compose up --build
```

---

### 3. API будет доступно по адресу

```text
http://localhost:5000
```

---

## 🗄️ База данных

PostgreSQL запускается в отдельном Docker-контейнере.

Параметры подключения:

| Параметр | Значение     |
| -------- | ------------ |
| Database | ads_db       |
| User     | ads_user     |
| Password | ads_password |
| Host     | db           |
| Port     | 5432         |

---

## 📌 API Endpoints

### ➕ Создать объявление

**POST** `/ads`

#### Тело запроса

```json
{
  "title": "Заголовок",
  "description": "Описание",
  "owner": "Владелец"
}
```

#### Ответ

```json
{
  "id": 1,
  "title": "Заголовок",
  "description": "Описание",
  "created_at": "2026-06-06T12:00:00",
  "owner": "Владелец"
}
```

---

### 📥 Получить объявление

**GET** `/ads/{id}`

#### Ответ

```json
{
  "id": 1,
  "title": "Заголовок",
  "description": "Описание",
  "created_at": "2026-06-06T12:00:00",
  "owner": "Владелец"
}
```

---

### ✏️ Обновить объявление

**PUT** `/ads/{id}`

#### Тело запроса

```json
{
  "title": "Новый заголовок"
}
```

#### Ответ

```json
{
  "id": 1,
  "title": "Новый заголовок",
  "description": "Описание",
  "created_at": "2026-06-06T12:00:00",
  "owner": "Владелец"
}
```

---

### ❌ Удалить объявление

**DELETE** `/ads/{id}`

#### Ответ

```json
{
  "message": "Ad deleted"
}
```

---

## 🧪 Проверка работы сервиса

### Создание объявления

```bash
curl -X POST http://localhost:5000/ads \
-H "Content-Type: application/json" \
-d '{
  "title":"Продам велосипед",
  "description":"Почти новый",
  "owner":"Ivan"
}'
```

### Получение объявления

```bash
curl http://localhost:5000/ads/1
```

### Удаление объявления

```bash
curl -X DELETE http://localhost:5000/ads/1
```

---

## 🐳 Docker

### Запуск

```bash
docker-compose up --build
```

### Остановка

```bash
docker-compose down
```

### Удаление контейнеров и томов

```bash
docker-compose down -v
```

---

## ⚠️ Особенности реализации

* Используется асинхронный веб-фреймворк **aiohttp**
* Работа с PostgreSQL осуществляется через **SQLAlchemy Async** и **asyncpg**
* Таблицы создаются автоматически при запуске приложения
* Приложение запускается внутри Docker-контейнера
* Для взаимодействия с БД используется ORM SQLAlchemy
* Реализовано ожидание готовности PostgreSQL перед запуском приложения

---

## 🎓 Домашнее задание

Проект выполнен в рамках домашнего задания по теме **«Aiohttp»** курса **«Python в веб-разработке»**.

---

## 🧠 Автор

**Гусев Павел**

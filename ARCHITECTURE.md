# Архитектура Образовательной Платформы

## 1. Ключевые функции для MVP

### Студент
- Регистрация и вход.
- Просмотр списка курсов.
- Запись на курс.
- Просмотр материалов курса.

### Родитель
- Регистрация и вход.
- Привязка своего аккаунта к аккаунту ребенка.
- Просмотр курсов, на которые записан ребенок.
- Просмотр прогресса ребенка.

### Администратор
- Вход в админ-панель.
- Управление курсами (создание, редактирование).
- Управление пользователями.

## 2. Схема архитектуры микросервисов

В рамках Django-проекта будут созданы следующие приложения:

- `auth_service`: Управление пользователями, JWT-аутентификация.
- `lms_service`: Управление курсами, уроками, прогрессом студентов.
- `crm_service`: Связь между родителями и студентами, отчеты.

## 3. API контракты (Эндпоинты)

### Auth Service
- `POST /api/auth/register/`
- `POST /api/auth/login/`
- `GET /api/auth/users/{user_id}/`

### LMS Service
- `GET /api/lms/courses/`
- `POST /api/lms/courses/`
- `GET /api/lms/courses/{course_id}/`
- `POST /api/lms/enroll/`

### CRM Service
- `POST /api/crm/parent/link/`
- `GET /api/crm/parent/students/`

## 4. Схема Базы Данных

### Auth Service
- Модель `User` (расширенная стандартная)
  - `id` (PK)
  - `username`
  - `email`
  - `password`
  - `role` ('student', 'parent', 'admin')

### LMS Service
- Модель `Course`
  - `id` (PK)
  - `title`
  - `description`
- Модель `Lesson`
  - `id` (PK)
  - `course` (FK to Course)
  - `title`
  - `content`
- Модель `Enrollment`
  - `id` (PK)
  - `student` (FK to User)
  - `course` (FK to Course)

### CRM Service
- Модель `ParentStudentLink`
  - `id` (PK)
  - `parent` (FK to User)
  - `student` (FK to User)

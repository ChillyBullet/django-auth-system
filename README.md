# Система аутентификации и авторизации

## Описание
Backend-приложение с собственной системой аутентификации и авторизации на Django + DRF.

## Структура базы данных

### Таблицы аутентификации:
1. **users** - Пользователи системы
   - id (PK)
   - first_name, last_name, middle_name
   - email (unique)
   - password_hash
   - is_active (мягкое удаление)
   - created_at, updated_at, deleted_at

2. **user_sessions** - Сессии пользователей
   - id (PK)
   - user_id (FK → users)
   - token (JWT токен)
   - created_at, expires_at
   - is_active

### Таблицы авторизации:
3. **roles** - Роли пользователей
   - id (PK)
   - name (unique)
   - description

4. **user_roles** - Связь пользователей и ролей (many-to-many)
   - id (PK)
   - user_id (FK → users)
   - role_id (FK → roles)

5. **business_elements** - Бизнес-объекты системы
   - id (PK)
   - name
   - code (unique)

6. **access_role_rules** - Правила доступа ролей
   - id (PK)
   - role_id (FK → roles)
   - element_id (FK → business_elements)
   - read_permission, read_all_permission
   - create_permission
   - update_permission, update_all_permission
   - delete_permission, delete_all_permission

## Правила доступа

### Уровни прав:
1. **Чтение (read)** - просмотр своих объектов
2. **Чтение всех (read_all)** - просмотр всех объектов
3. **Создание (create)** - создание новых объектов
4. **Обновление своих (update)** - изменение своих объектов
5. **Обновление всех (update_all)** - изменение любых объектов
6. **Удаление своих (delete)** - удаление своих объектов
7. **Удаление всех (delete_all)** - удаление любых объектов

### Роли по умолчанию:
1. **Администратор (admin)** - полные права на все объекты
2. **Менеджер (manager)** - чтение и создание всех объектов, без удаления
3. **Пользователь (user)** - работа только со своими объектами

## API Endpoints

### Аутентификация (`/api/auth/`):
- `POST /register/` - регистрация
- `POST /login/` - вход (получение JWT токена)
- `POST /logout/` - выход
- `GET /profile/` - просмотр профиля
- `PUT /profile/` - обновление профиля
- `POST /change-password/` - смена пароля
- `POST /delete-account/` - удаление аккаунта

### Управление правами (`/api/permissions/`):
- `GET /roles/` - список ролей (только для администраторов)
- `POST /assign-role/` - назначение роли пользователю
- `GET /access-rules/` - список правил доступа
- `PUT /access-rules/<id>/` - обновление правила
- `POST /check-permission/` - проверка прав пользователя

### Бизнес-объекты (`/api/business/`):
- `GET /products/` - список товаров
- `POST /products/` - создание товара
- `GET /products/<id>/` - детали товара
- `PUT /products/<id>/` - обновление товара
- `DELETE /products/<id>/` - удаление товара
- `GET /orders/` - список заказов

## Запуск проекта

1. Установите зависимости:
   ```bash
   pip install -r requirements.txt

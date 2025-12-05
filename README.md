WebAnnouncementBoard

## Описание

Backend-приложение для системы аутентификации и авторизации.

## Функционал:

- Авторизация и аутентификация пользователей.
- Распределение ролей между пользователями (пользователь, админ, гость, менеджер).
- CRUD для роли, пользователей, правила доступа, бизнес-элементов на сайте (админ может удалять 
или редактировать все записи, пользователи только свои бизнес-элементы, редактировать и мягко удалить свои профиль, 
менеджер может просмотреть и редактировать бизнес-элементы, гость может просмотреть бизнес-элементы).

## Технологии

### Backend
1. Веб-фреймворк, построение REST API: Django + DRF.
2. База данных: PostgreSQL
3. Контейнеризация: Docker + Docker Compose
4. JWT-аутентификация: Simple JWT

### Вспомогательные библиотеки

django-filter - фильтрация данных
Pillow - работа с изображениями
Poetry - управление зависимостями
drf-yasg - просмотр документации

## Запуск проекта

### Предварительные требования
1. Docker и Docker Compose установлены на вашей системе.
2. Git для клонирования репозитория

### Локальная установка
1. Клонируйте репозиторий
```
git clone git@github.com:albinakazartseva2215/own_auth_system.git
cd own_auth_system

```
2. Установите зависимости через Poetry:
```
poetry install

```
3. Создайте .env с данными из .env.example и вставьте секретные данные.
4. Примените миграции:
```

python manage.py migrate

```
5. Создайте суперпользователя:
```

python manage.py csu

```
6. Запустите сервер разработки:
```

python manage.py runserver

```

### Запуск через Docker
1. Запустите проект с помощью Docker Compose:
```
docker-compose up -d --build

```
2. Проект будет доступен по адресу: http://localhost:8000
5. Остановка проекта:
```
docker-compose down

```

## API Endpoints
### Аутентификация
POST /users/register/ - регистрация пользователя

POST /users/login/ - авторизация (получение JWT-токенов)

PUT /users/update/ - обновление пользователя

DELETE/users/soft_delete/ - мягкое удаление пользователя (is_active: False)

POST /users/logout/ - действие токена 15 минут и автоматический logout

### Роли
GET /users/roles/ - список ролей

POST /users/roles/ - создание роли

GET /users/roles/{id}/ - детали роли

PUT /users/roles/{id}/ - обновление роли

DELETE /users/roles/{id}/ - удаление роли

POST /users/roles/ - создание роли

GET /users/roles/{id}/ - детали роли

PUT /users/roles/{id}/ - обновление роли

DELETE /users/roles/{id}/ - удаление роли

### Права доступа
GET /users/access_roles_rules/ - список прав доступа

POST /users/access_roles_rules/ - создание отзыва

GET /users/access_roles_rules/{id}/ - детали отзыва

PUT /users/access_roles_rules/{id}/ - обновление отзыва

DELETE /users/access_roles_rules/{id}/ - удаление отзыва

### Бизнес-элементы
GET /business_elements/access_roles_rules/ - список элементов

POST /business_elements/access_roles_rules/ - создание элементов

GET /business_elements/access_roles_rules/{id}/ - детали элементов

PUT /business_elements/access_roles_rules/{id}/ - обновление элементов

DELETE/business_elements/access_roles_rules/{id}/ - удаление элементов

### API документация
swagger/

## Загрузка данных из фикстур
Для загрузки фикстур используйте команду:
```

python manage.py loaddata role_fixture.json
python manage.py loaddata rules_fixture.json
python manage.py loaddata user_fixture.json
python manage.py loaddata elements_fixture.json
```

## Настройка
Основные настройки проекта находятся в config/settings.py. Вы можете настроить:

Базу данных (по умолчанию PostgreSQL)

REST_FRAMEWORK

JWT-настройки

## Разработка
### Code Style
Проект использует стандартные инструменты для поддержания качества кода:

#### Проверка стиля кода
```

flake8 .

```
#### Сортировка импортов
```
isort .

```

#### Форматирование кода
```

black .

```
### Добавление новых функций
- Создайте ветку для новой функциональности

- Реализуйте изменения

- Создайте Pull Request

# Сервис-аналог Медиицинской Информационной Системы

## Инструкция по локальному развертыванию
### 1. клонировать репозиторий
```bash
git clone github.com/sp-va/medinfsys
cd medinfsys
```

### 3. Собрать образы и запустить контейнеры:
```bash
docker compose up --build
```

### 4. Взаимодействие с API по адресу: http://localhost:8000

### 5. Доступные эндпоинты
- admin/ -- работа с админ-панелью;
- api/users/register -- создание нового пользователя
- api/token -- получение новых access + refresh токенов
- api/token/refresh -- получение нового access токена по имеющемуся refresh
- api/consultations -- получение списка консультаций, создание новой консультации
- api/consultations/:pk -- удаление консультации, изменение консультации
- api/consultations?status=string -- получение консультаций по статусу
- api/consultations?search=string -- поиск консультаций по ФИО докторов и пациентов
- api/consultations?ordering=created_at -- список консультаций с сортировкой по дате создания
- api/clinics -- получение списка имеющихся клиник и добавление новых


### 6. Запуск тестов
После запуска контейнеров приложения в командной строке основной системы ввести следующую команду:

```bash
docker exec -it medinfsys-backend-1 pytest
```

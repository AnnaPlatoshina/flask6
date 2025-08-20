Flask REST API для управления пользователями
Простое REST API приложение на Flask для выполнения CRUD операций с пользователями.

📋 Функциональность
GET /users - получить всех пользователей

GET /users/<id> - получить пользователя по ID

POST /users - создать нового пользователя

PUT /users/<id> - обновить данные пользователя

DELETE /users/<id> - удалить пользователя

🛠 Технологии
Python 3.8+

Flask 2.0+

JSON для данных

📦 Установка и запуск
Клонируйте репозиторий:

bash
git clone <ваш-репозиторий>
cd flask6
Установите зависимости:

bash
pip install flask
Запустите приложение:

bash
python main.py
Сервер запустится на http://127.0.0.1:5000

📡 API Endpoints
Получить всех пользователей
bash
GET http://127.0.0.1:5000/users
Ответ:

json
[
  {
    "id": 1,
    "name": "Иван",
    "email": "ivan@mail.ru"
  },
  {
    "id": 2,
    "name": "Мария", 
    "email": "maria@yandex.ru"
  }
]
Получить пользователя по ID
bash
GET http://127.0.0.1:5000/users/1
Ответ:

json
{
  "id": 1,
  "name": "Иван",
  "email": "ivan@mail.ru"
}
Создать нового пользователя
bash
POST http://127.0.0.1:5000/users
Content-Type: application/json

{
  "name": "Анна",
  "email": "anna@mail.ru"
}
Ответ:

json
{
  "id": 3,
  "name": "Анна",
  "email": "anna@mail.ru"
}
Обновить пользователя
bash
PUT http://127.0.0.1:5000/users/1
Content-Type: application/json

{
  "name": "Новое Имя",
  "email": "new@email.ru"
}
Ответ:

json
{
  "id": 1,
  "name": "Новое Имя",
  "email": "new@email.ru"
}
Удалить пользователя
bash
DELETE http://127.0.0.1:5000/users/1
Ответ:

json
{
  "message": "Пользователь удален"
}
🧪 Тестирование
С помощью curl (Windows):
bash
# Получить всех пользователей
curl http://127.0.0.1:5000/users

# Получить пользователя по ID
curl http://127.0.0.1:5000/users/1

# Создать пользователя
curl -X POST http://127.0.0.1:5000/users -H "Content-Type: application/json" -d "{\"name\":\"Анна\", \"email\":\"anna@mail.ru\"}"

# Обновить пользователя
curl -X PUT http://127.0.0.1:5000/users/1 -H "Content-Type: application/json" -d "{\"name\":\"Новое Имя\"}"

# Удалить пользователя
curl -X DELETE http://127.0.0.1:5000/users/1
С помощью Postman:
Установите Postman

Создайте новые запросы для каждого endpoint

Убедитесь, что для POST/PUT установлен Header:

Content-Type: application/json

📁 Структура проекта
text
flask6/
├── main.py          # Основной файл приложения
├── README.md        # Документация
└── requirements.txt # Зависимости
⚙️ Настройки
Приложение запускается в debug mode на порту 5000. Для продакшена рекомендуется:

Отключить debug mode

Использовать production WSGI сервер (Gunicorn, uWSGI)

Настроить правильные CORS headers

🐛 Решение проблем
Ошибка 404:
Убедитесь, что сервер запущен

Проверьте правильность URL

Ошибка 415 (Unsupported Media Type):
Убедитесь, что header Content-Type: application/json установлен

Проверьте формат JSON данных

Ошибки кодировки:
Используйте escape последовательности для кириллицы в curl

Или используйте файлы с данными

📝 Лицензия
MIT License - можно свободно использовать и модифицировать.

🤝 Вклад
Форкните репозиторий

Создайте feature branch

Сделайте commit изменений

Откройте Pull Request
from flask import Flask, request, jsonify
import json

app = Flask(__name__)

# Имитация базы данных с явным указанием кодировки
users = [
    {"id": 1, "name": "Иван", "email": "ivan@mail.ru"},
    {"id": 2, "name": "Мария", "email": "maria@yandex.ru"},
    {"id": 3, "name": "Петр", "email": "petr@gmail.com"}
]


@app.route('/')
def home():
    return """
    <h1>🚀 Flask API успешно работает!</h1>
    <p>Доступные endpoints:</p>
    <ul>
        <li><a href="/users">GET /users</a> - все пользователи</li>
        <li><a href="/users/1">GET /users/1</a> - пользователь с ID 1</li>
    </ul>
    """


# GET - получить всех пользователей
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200


# GET с параметром - получить конкретного пользователя
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = next((user for user in users if user['id'] == user_id), None)
    if user:
        return jsonify(user), 200
    return jsonify({"error": "Пользователь не найден"}), 404


# POST - создать нового пользователя
@app.route('/users', methods=['POST'])
def create_user():
    try:
        data = request.get_json()

        if not data or 'name' not in data or 'email' not in data:
            return jsonify({"error": "Необходимо указать name и email"}), 400

        new_user = {
            "id": len(users) + 1,
            "name": data['name'],
            "email": data['email']
        }

        users.append(new_user)
        return jsonify(new_user), 201
    except Exception as e:
        return jsonify({"error": f"Ошибка обработки JSON: {str(e)}"}), 400


# PUT - обновить пользователя
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    try:
        user = next((user for user in users if user['id'] == user_id), None)
        if not user:
            return jsonify({"error": "Пользователь не найден"}), 404

        data = request.get_json()
        if 'name' in data:
            user['name'] = data['name']
        if 'email' in data:
            user['email'] = data['email']

        return jsonify(user), 200
    except Exception as e:
        return jsonify({"error": f"Ошибка обработки JSON: {str(e)}"}), 400


# DELETE - удалить пользователя
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    global users
    user = next((user for user in users if user['id'] == user_id), None)
    if not user:
        return jsonify({"error": "Пользователь не найден"}), 404

    users = [user for user in users if user['id'] != user_id]
    return jsonify({"message": "Пользователь удален"}), 200


if __name__ == '__main__':
    app.run(debug=True)


    # POST - создать нового пользователя
    @app.route('/users', methods=['POST'])
    def create_user():
        try:
            # Явно проверяем Content-Type
            if not request.is_json:
                return jsonify({"error": "Content-Type должен быть application/json"}), 415

            data = request.get_json()

            if not data or 'name' not in data or 'email' not in data:
                return jsonify({"error": "Необходимо указать name и email"}), 400

            new_user = {
                "id": len(users) + 1,
                "name": data['name'],
                "email": data['email']
            }

            users.append(new_user)
            return jsonify(new_user), 201
        except Exception as e:
            return jsonify({"error": f"Ошибка обработки JSON: {str(e)}"}), 400
from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

# Хранилище пользователей (в реальности - база данных)
users_db = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username', '').strip()
    email = data.get('email', '').strip()
    password = data.get('password', '')

    # Валидация
    if len(username) < 3:
        return jsonify({'success': False, 'error': 'Имя пользователя слишком короткое'}), 400

    if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
        return jsonify({'success': False, 'error': 'Некорректный email'}), 400

    if len(password) < 6:
        return jsonify({'success': False, 'error': 'Пароль должен быть не менее 6 символов'}), 400

    if username in users_db:
        return jsonify({'success': False, 'error': 'Пользователь уже существует'}), 400

    # Регистрация успешна
    users_db[username] = {'email': email, 'password': password}
    return jsonify({'success': True, 'message': 'Регистрация успешна!'})

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username', '').strip()
    password = data.get('password', '')

    if username not in users_db:
        return jsonify({'success': False, 'error': 'Пользователь не найден'}), 404

    if users_db[username]['password'] != password:
        return jsonify({'success': False, 'error': 'Неверный пароль'}), 401

    return jsonify({'success': True, 'message': 'Авторизация успешна!'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
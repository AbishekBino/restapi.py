from flask import Flask, jsonify, request, abort

app = Flask(__name__)

# In-memory user storage
users = {
    1: {"name": "Alice", "email": "alice@example.com"},
    2: {"name": "Bob", "email": "bob@example.com"}
}

@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users)

@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if user is None:
        abort(404)
    return jsonify(user)

@app.route('/users', methods=['POST'])
def add_user():
    if not request.json or 'name' not in request.json or 'email' not in request.json:
        abort(400)
    new_id = max(users.keys(), default=0) + 1
    user = {
        "name": request.json['name'],
        "email": request.json['email']
    }
    users[new_id] = user
    return jsonify({"id": new_id, **user}), 201

@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        abort(404)
    if not request.json:
        abort(400)
    user = users[user_id]
    user['name'] = request.json.get('name', user['name'])
    user['email'] = request.json.get('email', user['email'])
    users[user_id] = user
    return jsonify(user)

@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        abort(404)
    del users[user_id]
    return jsonify({"result": True})

if __name__ == '__main__':
    app.run(debug=True)


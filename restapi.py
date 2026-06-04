from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory user storage
users = [
    {"id": 1, "name": "Hariish", "email": "hariish@example.com"},
    {"id": 2, "name": "John", "email": "john@example.com"}
]

# GET all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users)


# GET user by ID
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    for user in users:
        if user["id"] == user_id:
            return jsonify(user)

    return jsonify({"message": "User not found"}), 404


# POST - Add new user
@app.route('/users', methods=['POST'])
def add_user():

    data = request.get_json()

    new_user = {
        "id": len(users) + 1,
        "name": data["name"],
        "email": data["email"]
    }

    users.append(new_user)

    return jsonify({
        "message": "User added successfully",
        "user": new_user
    }), 201


# PUT - Update user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):

    data = request.get_json()

    for user in users:
        if user["id"] == user_id:

            user["name"] = data.get("name", user["name"])
            user["email"] = data.get("email", user["email"])

            return jsonify({
                "message": "User updated successfully",
                "user": user
            })

    return jsonify({"message": "User not found"}), 404


# DELETE user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):

    for user in users:
        if user["id"] == user_id:

            users.remove(user)

            return jsonify({
                "message": "User deleted successfully"
            })

    return jsonify({"message": "User not found"}), 404


if __name__ == '__main__':
    app.run(debug=True)
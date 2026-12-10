from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)

CORS(app)

# demo users, the tokens are fake for this assignment
users = {
    "student": {
        "password": "password",
        "token": "student-jwt-token",
        "role": "student",
        "name": "Student User"
    },
    "admin": {
        "password": "password",
        "token": "admin-jwt-token",
        "role": "admin",
        "name": "Admin User"
    }
}


@app.route("/login", methods=["POST"])
def login():

    data = request.get_json(silent=True) or {}

    username = data.get("username")
    password = data.get("password")

    user = users.get(username)

    if user and user["password"] == password:

        return jsonify({
            "token": user["token"],
            "role": user["role"],
            "name": user["name"]
        })

    return jsonify({
        "message": "Invalid credentials"
    }), 401


@app.route("/profile")
def profile():

    # the token comes in the Authorization header as "Bearer <token>"
    header = request.headers.get("Authorization", "")
    token = header.replace("Bearer ", "")

    for user in users.values():
        if user["token"] == token:
            return jsonify({
                "message": "Protected profile data"
            })

    return jsonify({
        "message": "Unauthorized"
    }), 401


if __name__ == "__main__":
    app.run(debug=True)

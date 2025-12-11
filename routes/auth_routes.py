from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from services.jwt_service import generate_token

auth_bp = Blueprint('auth_bp', __name__)

@auth_bp.route('/api/login', methods=["POST"])
def login():
    try:
        data = request.get_json(force=True)
        username = data.get("username")
        password = data.get("password")

        if not username or not password:
            return jsonify({"success": False, "message": "Incorrect Username or Password"}), 400

        # Import here to avoid circular import
        from app import mysql
        cursor = mysql.connection.cursor()
        cursor.execute(
            "SELECT user_id, username, password_hash, role FROM users WHERE username=%s",
            (username,)
        )
        user = cursor.fetchone()
        cursor.close()

        if not user:
            return jsonify({"success": False, "message": "Invalid User"}), 405

        user_id, db_username, db_password_hash, role = user

        if not check_password_hash(db_password_hash, password):
            return jsonify({"success": False, "message": "Invalid password"}), 401

        # generate token
        token = generate_token(db_username, role)

        return jsonify({
            "success": True,
            "username": db_username,
            "role": role,
            "token": token
        }), 200

    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

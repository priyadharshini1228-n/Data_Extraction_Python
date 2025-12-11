import jwt

def generate_token(username, role, secret_key='12345', algorithm='HS256'):
    payload = {
        'username': username,
        'role': role
    }
    token = jwt.encode(payload, secret_key, algorithm=algorithm)
    return token

def token_required(f):
    from functools import wraps
    from flask import request, jsonify

    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        if 'Authorization' in request.headers:
            token = request.headers['Authorization'].split(" ")[1]  # Assuming Bearer token

        if not token:
            return jsonify({'message': 'Token is missing!'}), 401

        try:
            data = jwt.decode(token, '12345', algorithms=['HS256'])
            current_user = data['username']
            current_role = data['role']
        except jwt.ExpiredSignatureError:
            return jsonify({'message': 'Token has expired!'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'message': 'Invalid token!'}), 401

        return f(current_user, current_role, *args, **kwargs)

    return decorated
from flask import Flask
from flask_cors import CORS
from database import mysql

app = Flask(__name__)
CORS(app)

# DB CONFIG
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Spm@12345'
app.config['MYSQL_DB'] = 'restaurant_db'

mysql.init_app(app)

# Import routes AFTER mysql is ready
from routes.orders_routes import order_bp
from routes.auth_routes import auth_bp

app.register_blueprint(order_bp)
app.register_blueprint(auth_bp)

if __name__ == "__main__":
    app.run(debug=True)

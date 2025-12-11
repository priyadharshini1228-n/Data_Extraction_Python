from flask import Blueprint, jsonify
from services.jwt_service import token_required
from services.order_service import fetch_all_orders

order_bp = Blueprint('order_bp', __name__)

@order_bp.route('/api/orders', methods=["GET"])
@token_required
def get_orders(current_user, current_role):
    try:
        orders = fetch_all_orders()
        return jsonify({"success": True, "orders": orders}), 200

    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

"""Placeholder delivery scheduling routes."""

from flask import jsonify

from models.user import UserRole
from modules.auth.decorators import roles_required
from . import delivery_bp, services

delivery_bp.route("/api/delivery/schedule", methods=["POST"])
roles_required(UserRole.EMPLOYEE, UserRole.MANAGER, UserRole.SUPERADMIN)
def schedule_delivery():
    data = request.get_json()
    orders = data.get("orders")

    if not orders:
        return jsonify({"error": "No orders provided"}), 400

    try:
        result = services.process_deliveries(orders)
        return jsonify(result), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500
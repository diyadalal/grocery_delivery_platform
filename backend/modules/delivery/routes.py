from flask import jsonify, request

from models.user import UserRole
from modules.auth.decorators import roles_required
from . import delivery_bp, services


delivery_bp.route("/api/delivery/schedule", methods=["POST"])
roles_required(UserRole.EMPLOYEE, UserRole.MANAGER, UserRole.SUPERADMIN)
def schedule_delivery():

    try:
        orders = services.get_ready_orders()

        if not orders:
            return jsonify({"message": "No ready orders"}), 200

        result = services.process_deliveries(orders)
        return jsonify(result), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500
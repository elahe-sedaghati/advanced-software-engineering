from flask import Blueprint, request, jsonify
from services.payment_service import PaymentService

payments_bp = Blueprint("payments", __name__)

@payments_bp.get("/")
def list_payments():
    return jsonify(PaymentService.get_all())

@payments_bp.post("/")
def add_payment():
    payment, error = PaymentService.create(request.get_json(silent=True) or {})
    if error:
        return jsonify({"error": error}), 400
    return jsonify(payment), 201

@payments_bp.patch("/<int:payment_id>/pay")
def pay_payment(payment_id):
    payment = PaymentService.mark_paid(payment_id)
    if not payment:
        return jsonify({"error": "پرداخت پیدا نشد"}), 404
    return jsonify(payment)
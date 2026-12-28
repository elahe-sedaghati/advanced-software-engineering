from flask import Blueprint, request, jsonify
from services.enrollment_service import EnrollmentService

enrollments_bp = Blueprint("enrollments", __name__)

@enrollments_bp.get("/")
def list_enrollments():
    return jsonify(EnrollmentService.get_all())

@enrollments_bp.post("/")
def add_enrollment():
    enrollment, error = EnrollmentService.create(request.get_json(silent=True) or {})
    if error:
        return jsonify({"error": error}), 400
    return jsonify(enrollment), 201
from flask import Blueprint, request, jsonify
from services.grade_service import GradeService

grades_bp = Blueprint("grades", __name__)

@grades_bp.get("/")
def list_grades():
    return jsonify(GradeService.get_all())

@grades_bp.post("/")
def add_grade():
    grade, error = GradeService.create(request.get_json(silent=True) or {})
    if error:
        return jsonify({"error": error}), 400
    return jsonify(grade), 201
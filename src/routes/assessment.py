from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from src.models.user import db
from src.models.assessment import Assessment

assessment_bp = Blueprint("assessment", __name__)

@assessment_bp.route("/assessments", methods=["POST"])
@login_required
def create_assessment():
    data = request.get_json()
    score = data.get("score")
    recommendations = data.get("recommendations")

    if score is None:
        return jsonify({"message": "Score é obrigatório"}), 400

    new_assessment = Assessment(
        user_id=current_user.id,
        score=score,
        recommendations=recommendations
    )
    db.session.add(new_assessment)
    db.session.commit()

    return jsonify({"message": "Avaliação criada com sucesso", "assessment": new_assessment.to_dict()}), 201

@assessment_bp.route("/assessments", methods=["GET"])
@login_required
def get_assessments():
    assessments = Assessment.query.filter_by(user_id=current_user.id).all()
    return jsonify([assessment.to_dict() for assessment in assessments]), 200

@assessment_bp.route("/assessments/<int:assessment_id>", methods=["GET"])
@login_required
def get_assessment(assessment_id):
    assessment = Assessment.query.filter_by(id=assessment_id, user_id=current_user.id).first()
    if not assessment:
        return jsonify({"message": "Avaliação não encontrada"}), 404
    return jsonify(assessment.to_dict()), 200


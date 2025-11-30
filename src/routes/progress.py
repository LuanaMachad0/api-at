from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from src.models.user import db
from src.models.progress import Progress

progress_bp = Blueprint("progress", __name__)

@progress_bp.route("/progress", methods=["POST"])
@login_required
def create_progress():
    data = request.get_json()
    lesson_id = data.get("lesson_id")
    status = data.get("status")

    if lesson_id is None or not status:
        return jsonify({"message": "ID da lição e status são obrigatórios"}), 400

    new_progress = Progress(
        user_id=current_user.id,
        lesson_id=lesson_id,
        status=status
    )
    db.session.add(new_progress)
    db.session.commit()

    return jsonify({"message": "Progresso registrado com sucesso", "progress": new_progress.to_dict()}), 201

@progress_bp.route("/progress", methods=["GET"])
@login_required
def get_progress():
    progress_entries = Progress.query.filter_by(user_id=current_user.id).all()
    return jsonify([entry.to_dict() for entry in progress_entries]), 200

@progress_bp.route("/progress/<int:progress_id>", methods=["GET"])
@login_required
def get_progress_entry(progress_id):
    progress_entry = Progress.query.filter_by(id=progress_id, user_id=current_user.id).first()
    if not progress_entry:
        return jsonify({"message": "Entrada de progresso não encontrada"}), 404
    return jsonify(progress_entry.to_dict()), 200

@progress_bp.route("/progress/<int:progress_id>", methods=["PUT"])
@login_required
def update_progress_entry(progress_id):
    progress_entry = Progress.query.filter_by(id=progress_id, user_id=current_user.id).first()
    if not progress_entry:
        return jsonify({"message": "Entrada de progresso não encontrada"}), 404

    data = request.get_json()
    progress_entry.lesson_id = data.get("lesson_id", progress_entry.lesson_id)
    progress_entry.status = data.get("status", progress_entry.status)
    db.session.commit()

    return jsonify({"message": "Progresso atualizado com sucesso", "progress": progress_entry.to_dict()}), 200

@progress_bp.route("/progress/<int:progress_id>", methods=["DELETE"])
@login_required
def delete_progress_entry(progress_id):
    progress_entry = Progress.query.filter_by(id=progress_id, user_id=current_user.id).first()
    if not progress_entry:
        return jsonify({"message": "Entrada de progresso não encontrada"}), 404

    db.session.delete(progress_entry)
    db.session.commit()

    return jsonify({"message": "Progresso excluído com sucesso"}), 200


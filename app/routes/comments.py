from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import Comment, Task
from app import db
from app.schemas import comment_schema

comments_bp = Blueprint('comments_bp', __name__)

@comments_bp.route('/<int:task_id>/comments', methods=['POST'])
@jwt_required()
def add_comment(task_id):
    """Añade un comentario a una tarea específica."""
    # Verificamos que la tarea exista.
    Task.query.get_or_404(task_id)
    
    identity = get_jwt_identity()
    data = request.get_json()
    
    content = data.get('content')
    if not content:
        return jsonify({"msg": "El contenido del comentario no puede estar vacío"}), 400

    new_comment = Comment(
        content=content,
        task_id=task_id,
        author_id=identity['id']
    )
    db.session.add(new_comment)
    db.session.commit()
    
    return jsonify(comment_schema.dump(new_comment)), 201

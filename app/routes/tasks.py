from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import Task, User
from app import db
from app.schemas import task_schema, tasks_schema

tasks_bp = Blueprint('tasks_bp', __name__)

@tasks_bp.route('/', methods=['POST'])
@jwt_required()
def create_task():
    """Crea una nueva tarea."""
    identity = get_jwt_identity()
    user = User.query.get(identity['id'])

    # Solo los administradores pueden crear tareas
    if user.role != 'admin':
        return jsonify({"msg": "Solo los administradores pueden crear tareas"}), 403

    data = request.get_json()
    new_task = Task(
        title=data['title'],
        description=data.get('description', ''),
        author_id=user.id
    )
    db.session.add(new_task)
    db.session.commit()
    return jsonify(task_schema.dump(new_task)), 201

@tasks_bp.route('/', methods=['GET'])
@jwt_required()
def get_all_tasks():
    """Obtiene todas las tareas."""
    tasks = Task.query.all()
    return jsonify(tasks_schema.dump(tasks)), 200

@tasks_bp.route('/<int:task_id>', methods=['GET'])
@jwt_required()
def get_task(task_id):
    """Obtiene una tarea específica por su ID."""
    task = Task.query.get_or_404(task_id)
    return jsonify(task_schema.dump(task)), 200

@tasks_bp.route('/<int:task_id>', methods=['PUT'])
@jwt_required()
def update_task(task_id):
    """Actualiza una tarea existente."""
    identity = get_jwt_identity()
    task = Task.query.get_or_404(task_id)

    # Solo el autor original o un admin pueden editar la tarea.
    if task.author_id != identity['id'] and identity.get('role') != 'admin':
        return jsonify({"msg": "No tienes permiso para editar esta tarea"}), 403

    data = request.get_json()
    task.title = data.get('title', task.title)
    task.description = data.get('description', task.description)
    task.status = data.get('status', task.status)
    db.session.commit()
    return jsonify(task_schema.dump(task)), 200

@tasks_bp.route('/<int:task_id>', methods=['DELETE'])
@jwt_required()
def delete_task(task_id):
    """Elimina una tarea."""
    identity = get_jwt_identity()
    task = Task.query.get_or_404(task_id)
    
    # Solo el autor original o un admin pueden eliminar la tarea.
    if task.author_id != identity['id'] and identity.get('role') != 'admin':
        return jsonify({"msg": "No tienes permiso para eliminar esta tarea"}), 403

    db.session.delete(task)
    db.session.commit()
    return jsonify({"msg": "Tarea eliminada correctamente"}), 200

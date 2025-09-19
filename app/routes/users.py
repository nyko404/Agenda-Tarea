from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import User
from app import db
from app.schemas import user_schema, users_schema
from functools import wraps

users_bp = Blueprint('users_bp', __name__)

# Decorador personalizado para verificar si el usuario es administrador
def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        identity = get_jwt_identity()
        if identity.get('role') != 'admin':
            return jsonify(msg="Acceso denegado: se requieren privilegios de administrador"), 403
        return fn(*args, **kwargs)
    return wrapper

@users_bp.route('/', methods=['GET'])
@jwt_required()
@admin_required
def get_all_users():
    """Obtiene todos los usuarios (solo para administradores)."""
    users = User.query.all()
    return jsonify(users_schema.dump(users)), 200

@users_bp.route('/<int:user_id>', methods=['PUT'])
@jwt_required()
def update_user(user_id):
    """Permite a un usuario editar sus propios datos."""
    identity = get_jwt_identity()
    
    # Un usuario solo puede editar su propio perfil, a menos que sea admin.
    if identity.get('id') != user_id and identity.get('role') != 'admin':
        return jsonify(msg="No tienes permiso para editar este usuario"), 403

    user = User.query.get_or_404(user_id)
    data = request.get_json()

    user.username = data.get('username', user.username)
    user.email = data.get('email', user.email)
    
    if 'password' in data and data['password']:
        user.set_password(data['password'])

    db.session.commit()
    return jsonify(user_schema.dump(user)), 200

@users_bp.route('/promote/<int:user_id>', methods=['PUT'])
@jwt_required()
@admin_required
def promote_to_admin(user_id):
    """Promueve a un usuario al rol de administrador (solo para admins)."""
    user = User.query.get_or_404(user_id)
    user.role = 'admin'
    db.session.commit()
    return jsonify({"msg": f"Usuario {user.username} ha sido promovido a administrador"}), 200

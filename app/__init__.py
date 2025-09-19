from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager
from flask_marshmallow import Marshmallow
from config import Config

# Inicialización de las extensiones de Flask.
# Se inicializan sin una aplicación para poder vincularlas más tarde en la factory.
db = SQLAlchemy()
bcrypt = Bcrypt()
jwt = JWTManager()
ma = Marshmallow()

def create_app(config_class=Config):
    """
    Crea y configura una instancia de la aplicación Flask.
    """
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Vinculamos las extensiones con la instancia de la aplicación.
    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)
    ma.init_app(app)

    # Importamos y registramos los Blueprints (nuestras rutas).
    # Esto mantiene el código de las rutas organizado en módulos.
    from app.routes.auth import auth_bp
    from app.routes.users import users_bp
    from app.routes.tasks import tasks_bp
    from app.routes.comments import comments_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(users_bp, url_prefix='/api/users')
    app.register_blueprint(tasks_bp, url_prefix='/api/tasks')
    # Los comentarios son un sub-recurso de las tareas
    app.register_blueprint(comments_bp, url_prefix='/api/tasks')

    return app

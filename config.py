import os
from dotenv import load_dotenv

# Cargamos las variables del archivo .env en el entorno actual.
load_dotenv()

class Config:
    """Configuraciones base de la aplicación."""
    # Clave secreta para proteger formularios y sesiones.
    SECRET_KEY = os.getenv('SECRET_KEY', 'default_secret_key_for_dev')
    
    # Configuración de SQLAlchemy para la conexión a la base de datos.
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Clave secreta para firmar los JSON Web Tokens (JWT).
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'default_jwt_secret_key_for_dev')
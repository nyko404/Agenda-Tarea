from app import ma
from app.models import User, Task, Comment

class UserSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = User
        # Campos a excluir al serializar (no queremos exponer el hash de la contraseña).
        exclude = ("password_hash",)
        load_instance = True

class CommentSchema(ma.SQLAlchemyAutoSchema):
    # Incluimos información del autor del comentario.
    author = ma.Nested(UserSchema(only=("id", "username")))
    class Meta:
        model = Comment
        include_fk = True # Incluir claves foráneas.
        load_instance = True

class TaskSchema(ma.SQLAlchemyAutoSchema):
    # Incluimos al autor de la tarea y los comentarios asociados.
    author = ma.Nested(UserSchema(only=("id", "username")))
    comments = ma.Nested(CommentSchema, many=True)
    class Meta:
        model = Task
        include_fk = True
        load_instance = True

# Instancias de los esquemas para ser usadas en las rutas.
user_schema = UserSchema()
users_schema = UserSchema(many=True)

task_schema = TaskSchema()
tasks_schema = TaskSchema(many=True)

comment_schema = CommentSchema()
comments_schema = CommentSchema(many=True)

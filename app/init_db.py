from app.database.database import Base, engine
from app.models.user import User
from app.models.materias import Materia
from app.models.usuario_materias import UsuarioMateria

# Crea todas las tablas si no existen
Base.metadata.create_all(bind=engine)

print("Tablas creadas correctamente")

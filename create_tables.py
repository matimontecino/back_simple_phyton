from app.database.database import Base, engine
from app.models.user import User

# Si después agregás más modelos, importalos aquí también:
# from app.models.materia import Materia
# from app.models.usuario_materia import UsuarioMateria

Base.metadata.create_all(bind=engine)
print("Tablas creadas correctamente")

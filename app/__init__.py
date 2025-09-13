    # app/init_db.py
from app.database.database import Base, engine
# importá los módulos con modelos para que SQLAlchemy los registre
import app.models.materias
import app.models.user
import app.models.usuario_materias

def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Tablas creadas correctamente ✅")

if __name__ == "__main__":
    create_tables()

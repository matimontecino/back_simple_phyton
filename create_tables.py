"""
Script para crear todas las tablas en la base de datos
Ejecuta este archivo una vez para crear las tablas iniciales
"""

from app.database.database import engine, Base
from app.models.materias import Materia
# Importa aquí todos tus otros modelos

def create_tables():
    """Crear todas las tablas definidas en los modelos"""
    try:
        print("Creando tablas en la base de datos...")
        Base.metadata.create_all(bind=engine)
        print("✅ Tablas creadas exitosamente!")
        
        # Verificar que la tabla materias existe
        from sqlalchemy import inspect
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        
        if "materias" in tables:
            print("✅ Tabla 'materias' creada correctamente")
        else:
            print("❌ Error: Tabla 'materias' no fue creada")
            
        print(f"Tablas en la base de datos: {tables}")
        
    except Exception as e:
        print(f"❌ Error al crear las tablas: {str(e)}")

if __name__ == "__main__":
    create_tables()
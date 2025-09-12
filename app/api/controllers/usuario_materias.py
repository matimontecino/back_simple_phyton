from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.usuario_materias import UsuarioMateria as UsuarioMateriaModel
from app.schemas.usuario_materias import UsuarioMateriaCreate, UsuarioMateria

def get_usuario_materias(db: Session):
    return db.query(UsuarioMateriaModel).all()

def create_usuario_materia(db: Session, usuario_materia: UsuarioMateriaCreate):
    # Validación para no duplicar relaciones
    existing = db.query(UsuarioMateriaModel).filter(
        UsuarioMateriaModel.usuario_id == usuario_materia.usuario_id,
        UsuarioMateriaModel.materia_id == usuario_materia.materia_id
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="La relación ya existe")
    
    db_um = UsuarioMateriaModel(
        usuario_id=usuario_materia.usuario_id,
        materia_id=usuario_materia.materia_id
    )
    db.add(db_um)
    db.commit()
    db.refresh(db_um)
    return db_um

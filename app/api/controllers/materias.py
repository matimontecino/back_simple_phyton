from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.materias import Materia as MateriaModel
from app.schemas.materia import MateriaCreate, Materia

def get_materias(db: Session):
    return db.query(MateriaModel).all()

def create_materia(db: Session, materia: MateriaCreate):
    db_materia = MateriaModel(
        nombre=materia.nombre,
        descripcion=materia.descripcion
    )
    db.add(db_materia)
    db.commit()
    db.refresh(db_materia)
    return db_materia

def delete_materia(db: Session, materia_id: int):
    materia = db.query(MateriaModel).filter(MateriaModel.id == materia_id).first()
    if not materia:
        raise HTTPException(status_code=404, detail="Materia no encontrada")
    db.delete(materia)
    db.commit()
    return materia

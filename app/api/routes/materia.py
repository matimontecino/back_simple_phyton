from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.schemas.materia import MateriaCreate, MateriaOut
from app.api.controllers import materias as materia_controller
from app.database.database import get_db

router = APIRouter(prefix="/materias", tags=["Materias"])

@router.get("/", response_model=List[MateriaOut])
def get_materias(db: Session = Depends(get_db)):
    return materia_controller.get_materias(db)

@router.post("/", response_model=MateriaOut)
def create_materia(materia: MateriaCreate, db: Session = Depends(get_db)):
    return materia_controller.create_materia(db, materia)

@router.delete("/{materia_id}", response_model=MateriaOut)
def delete_materia(materia_id: int, db: Session = Depends(get_db)):
    return materia_controller.delete_materia(db, materia_id)

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.schemas.materia import Materia, MateriaCreate
from app.api.controllers import materias as materia_controller
from app.database.database import get_db

router = APIRouter(prefix="/materias", tags=["Materias"])

@router.get("/", response_model=List[Materia])
def get_materias(db: Session = Depends(get_db)):
    return materia_controller.get_materias(db)

@router.post("/", response_model=Materia)
def create_materia(materia: MateriaCreate, db: Session = Depends(get_db)):
    return materia_controller.create_materia(db, materia)

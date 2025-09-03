from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from typing import List

router = APIRouter()

# Modelo de Materia
class Materia(BaseModel):
    id: int
    nombre: str

# Base de datos simulada
materias_db: List[Materia] = []

@router.get("/materias", response_model=List[Materia])
def get_materias():
    return materias_db

@router.post("/materias", response_model=Materia, status_code=status.HTTP_201_CREATED)
def create_materia(materia: Materia):
    for m in materias_db:
        if m.id == materia.id:
            raise HTTPException(status_code=400, detail="ID de materia ya existe")
    materias_db.append(materia)
    return materia
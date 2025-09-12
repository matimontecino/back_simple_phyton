from pydantic import BaseModel

class Materia(BaseModel):
    id: int | None = None
    nombre: str
    descripcion: str | None = None

class MateriaCreate(BaseModel):
    nombre: str
    descripcion: str | None = None

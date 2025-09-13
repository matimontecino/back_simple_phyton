from pydantic import BaseModel

class MateriaBase(BaseModel):
    nombre: str
    descripcion: str | None = None

class MateriaCreate(MateriaBase):
    pass

class MateriaOut(MateriaBase):
    id: int

    class Config:
        from_attributes = True

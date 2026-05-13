from pydantic import BaseModel

class CalificacionBase(BaseModel):
    alumno: str
    materia: str
    calificacion: float

class CalificacionCreate(CalificacionBase):
    pass

class CalificacionResponse(CalificacionBase):
    id: int

    class Config:
        from_attributes = True
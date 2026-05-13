from sqlalchemy.orm import Session
from app.api.models.calificacion import Calificacion
from app.api.schemas.calificacion import CalificacionCreate

def crear_calificacion(db: Session, calificacion: CalificacionCreate):
    db_calificacion = Calificacion(**calificacion.model_dump())
    db.add(db_calificacion)
    db.commit()
    db.refresh(db_calificacion)
    return db_calificacion
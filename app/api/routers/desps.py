from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.core.database import get_db
from app.api.schemas.calificacion import CalificacionCreate, CalificacionResponse
from app.api.crud.calificacion import crear_calificacion

router = APIRouter()

@router.post("/registrar", response_model=CalificacionResponse)
def registrar(calificacion: CalificacionCreate, db: Session = Depends(get_db)):
    return crear_calificacion(db, calificacion)
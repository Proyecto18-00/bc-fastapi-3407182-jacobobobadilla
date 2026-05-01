from fastapi import APIRouter
from app.models.modelos import Evento

router = APIRouter()

eventos = []

@router.get("/eventos")
def obtener_eventos():
    return eventos

@router.post("/eventos")
def crear_evento(evento: Evento):
    eventos.append(evento)
    return {"mensaje": "Evento creado"}
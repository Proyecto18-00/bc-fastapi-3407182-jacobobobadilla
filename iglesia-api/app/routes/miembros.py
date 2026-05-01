from fastapi import APIRouter
from app.models.modelos import Miembro

router = APIRouter()

miembros = []

@router.get("/miembros")
def obtener_miembros():
    return miembros

@router.post("/miembros")
def crear_miembro(miembro: Miembro):
    miembros.append(miembro)
    return {"mensaje": "Miembro agregado"} 
from fastapi import APIRouter
from app.models.modelos import Pastor

router = APIRouter()

pastores = []

@router.get("/pastores")
def obtener_pastores():
    return pastores

@router.post("/pastores")
def crear_pastor(pastor: Pastor):
    pastores.append(pastor)
    return {"mensaje": "Pastor agregado"} 
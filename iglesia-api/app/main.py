from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

from fastapi import FastAPI
from app.routes import miembros, pastores, eventos

app = FastAPI()

app.include_router(miembros.router)
app.include_router(pastores.router)
app.include_router(eventos.router) 

class Miembro(BaseModel):
    nombre: str
    edad: int

class Pastor(BaseModel):
    nombre: str
    edad: int

class Evento(BaseModel):
    nombre: str
    hora: str 

# Base
@app.get("/")
def inicio():
    return {"mensaje": "API de iglesia funcionando"}

# Base de datos falsa
miembros = []

# Obtener miembros
@app.get("/miembros")
def obtener_miembros():
    return miembros

# Crear miembro
@app.post("/miembros")
def crear_miembro(miembro: dict):
    miembros.append(miembro)
    return {"mensaje": "Miembro agregado", "data": miembro}

pastores = []

@app.get("/pastores")
def obtener_pastores():
    return pastores

@app.post("/pastores")
def crear_pastor(pastor: dict):
    pastores.append(pastor)
    return {"mensaje": "Pastor agregado", "data": pastor} 

eventos = []

@app.get("/eventos")
def obtener_eventos():
    return eventos

@app.post("/eventos")
def crear_evento(evento: dict):
    eventos.append(evento)
    return {"mensaje": "Evento creado", "data": evento}


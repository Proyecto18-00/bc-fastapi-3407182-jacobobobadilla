from pydantic import BaseModel

class Miembro(BaseModel):
    nombre: str
    edad: int

class Pastor(BaseModel):
    nombre: str
    edad: int

class Evento(BaseModel):
    nombre: str
    hora: str
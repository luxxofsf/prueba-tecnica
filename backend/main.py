from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum

app = FastAPI(title="Gestión de Productos")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Categoria(str, Enum):
    electronica = "electronica"
    ropa = "ropa"
    hogar = "hogar"
    deportes = "deportes"

class Producto(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100)
    precio: float = Field(..., gt=0)
    categoria: Categoria

productos_db: list[dict] = []

@app.post("/productos", status_code=201)
def agregar_producto(producto: Producto):
    nuevo = {"id": len(productos_db) + 1, **producto.dict()}
    productos_db.append(nuevo)
    return nuevo

@app.get("/productos")
def listar_productos(categoria: Optional[Categoria] = None):
    if categoria:
        return [p for p in productos_db if p["categoria"] == categoria]
    return productos_db
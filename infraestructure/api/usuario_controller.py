from fastapi import FastAPI, HTTPException, Depends, Response
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel

from domain.core.usuario import Usuario
from application.services.usuarios_service import UsuarioService
from infraestructure.adapters.usuario_repositorio_impl import UsuarioRepositorioImpl
from infraestructure.adapters.database import get_db

app = FastAPI(title="Microservicio de Usuarios", version="1.0.0")


# ==========================
# SCHEMAS (Pydantic)
# ==========================

class UsuarioCreate(BaseModel):
    nombre: str
    email: str
    telefono: Optional[str] = None


class UsuarioUpdate(BaseModel):
    nombre: Optional[str] = None
    email: Optional[str] = None
    telefono: Optional[str] = None


class UsuarioResponse(BaseModel):
    idusuario: int
    nombre: str
    email: str
    telefono: Optional[str] = None

    class Config:
        from_attributes = True


# ==========================
# DEPENDENCY INJECTION
# ==========================

def get_usuario_service(db: Session = Depends(get_db)) -> UsuarioService:
    repository = UsuarioRepositorioImpl(db)
    return UsuarioService(repository)


# ==========================
# ENDPOINTS
# ==========================

@app.post("/usuarios/", response_model=UsuarioResponse, status_code=201)
def crear_usuario(
    usuario_data: UsuarioCreate,
    service: UsuarioService = Depends(get_usuario_service)
):
    try:
        usuario = Usuario(
            idusuario=None,
            nombre=usuario_data.nombre,
            email=usuario_data.email,
            telefono=usuario_data.telefono
        )

        return service.crear_usuario(usuario)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/usuarios/{idusuario}", response_model=UsuarioResponse)
def obtener_usuario(
    idusuario: int,
    service: UsuarioService = Depends(get_usuario_service)
):
    usuario = service.obtener_usuario(idusuario)

    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    return usuario


@app.get("/usuarios/", response_model=List[UsuarioResponse])
def obtener_todos_usuarios(service: UsuarioService = Depends(get_usuario_service)):
    return service.obtener_todos_usuarios()


@app.put("/usuarios/{idusuario}", response_model=UsuarioResponse)
def actualizar_usuario(
    idusuario: int,
    usuario_data: UsuarioUpdate,
    service: UsuarioService = Depends(get_usuario_service)
):
    usuario_existente = service.obtener_usuario(idusuario)

    if not usuario_existente:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    try:
        usuario_actualizado = Usuario(
            idusuario=idusuario,
            nombre=usuario_data.nombre if usuario_data.nombre is not None else usuario_existente.nombre,
            email=usuario_data.email if usuario_data.email is not None else usuario_existente.email,
            telefono=usuario_data.telefono if usuario_data.telefono is not None else usuario_existente.telefono,
        )

        return service.actualizar_usuario(idusuario, usuario_actualizado)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.delete("/usuarios/{idusuario}", status_code=204)
def eliminar_usuario(
    idusuario: int,
    service: UsuarioService = Depends(get_usuario_service)
):
    success = service.eliminar_usuario(idusuario)

    if not success:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    return Response(status_code=204)

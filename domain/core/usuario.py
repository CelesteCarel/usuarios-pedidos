from pydantic import BaseModel, EmailStr
from typing import Optional

class Usuario(BaseModel):
    idusuario: Optional[int] = None
    nombre: str
    email: EmailStr
    telefono: Optional[str] = None
    
    class Config:
        from_attributes = True
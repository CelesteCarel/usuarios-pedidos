from abc import ABC, abstractmethod
from typing import List, Optional
from domain.core.usuario import Usuario

class UsuarioRepository(ABC):
    @abstractmethod
    def save(self, usuario: Usuario) -> Usuario:
        pass
    
    @abstractmethod
    def find_by_id(self, idusuario: int) -> Optional[Usuario]:
        pass
    
    @abstractmethod
    def find_all(self) -> List[Usuario]:
        pass
    
    @abstractmethod
    def update(self, idusuario: int, usuario: Usuario) -> Optional[Usuario]:
        pass
    
    @abstractmethod
    def delete(self, idusuario: int) -> bool:
        pass
    
    @abstractmethod
    def find_by_email(self, email: str) -> Optional[Usuario]:
        pass
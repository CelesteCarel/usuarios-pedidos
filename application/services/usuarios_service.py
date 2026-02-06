from typing import List, Optional
from domain.core.usuario import Usuario
from application.ports.usuario_repositorio import UsuarioRepository

class UsuarioService:
    def __init__(self, repository: UsuarioRepository):
        self.repository = repository
    
    def crear_usuario(self, usuario: Usuario) -> Usuario:
        existing_user = self.repository.find_by_email(usuario.email)
        if existing_user:
            raise ValueError("El email ya está registrado")
        
        return self.repository.save(usuario)
    
    def obtener_usuario(self, idusuario: int) -> Optional[Usuario]:
        return self.repository.find_by_id(idusuario)
    
    def obtener_todos_usuarios(self) -> List[Usuario]:
        return self.repository.find_all()
    
    def actualizar_usuario(self, idusuario: int, usuario: Usuario) -> Optional[Usuario]:
        existing_user = self.repository.find_by_id(idusuario)
        if not existing_user:
            raise ValueError("Usuario no encontrado")
        
        if usuario.email != existing_user.email:
            user_with_email = self.repository.find_by_email(usuario.email)
            if user_with_email and user_with_email.idusuario != idusuario:
                raise ValueError("El email ya está en uso por otro usuario")
        
        return self.repository.update(idusuario, usuario)
    
    def eliminar_usuario(self, idusuario: int) -> bool:
        return self.repository.delete(idusuario)
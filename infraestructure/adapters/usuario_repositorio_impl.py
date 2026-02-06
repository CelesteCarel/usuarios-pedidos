from typing import List, Optional
from sqlalchemy.orm import Session

from infraestructure.adapters.database import UsuarioDB
from domain.core.usuario import Usuario
from application.ports.usuario_repositorio import UsuarioRepository


class UsuarioRepositorioImpl(UsuarioRepository):
    def __init__(self, session: Session):
        self.session = session

    def save(self, usuario: Usuario) -> Usuario:
        db_usuario = UsuarioDB(**usuario.dict(exclude={"idusuario"}))
        self.session.add(db_usuario)
        self.session.commit()
        self.session.refresh(db_usuario)
        return Usuario.from_orm(db_usuario)

    def find_by_id(self, idusuario: int) -> Optional[Usuario]:
        db_usuario = (
            self.session.query(UsuarioDB)
            .filter(UsuarioDB.idusuario == idusuario)
            .first()
        )
        return Usuario.from_orm(db_usuario) if db_usuario else None

    def find_all(self) -> List[Usuario]:
        db_usuarios = self.session.query(UsuarioDB).all()
        return [Usuario.from_orm(usuario) for usuario in db_usuarios]

    def update(self, idusuario: int, usuario: Usuario) -> Optional[Usuario]:
        db_usuario = (
            self.session.query(UsuarioDB)
            .filter(UsuarioDB.idusuario == idusuario)
            .first()
        )

        if db_usuario:
            for key, value in usuario.dict(exclude={"idusuario"}).items():
                setattr(db_usuario, key, value)

            self.session.commit()
            self.session.refresh(db_usuario)
            return Usuario.from_orm(db_usuario)

        return None

    def delete(self, idusuario: int) -> bool:
        db_usuario = (
            self.session.query(UsuarioDB)
            .filter(UsuarioDB.idusuario == idusuario)
            .first()
        )

        if db_usuario:
            self.session.delete(db_usuario)
            self.session.commit()
            return True

        return False

    def find_by_email(self, email: str) -> Optional[Usuario]:
        db_usuario = (
            self.session.query(UsuarioDB)
            .filter(UsuarioDB.email == email)
            .first()
        )
        return Usuario.from_orm(db_usuario) if db_usuario else None

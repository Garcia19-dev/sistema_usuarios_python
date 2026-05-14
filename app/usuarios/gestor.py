"""
Módulo gestor de usuarios.
Responsable del registro, listado y búsqueda de usuarios del sistema.
"""

from .validaciones import ValidadorUsuarios, ValidacionError


class UsuarioNoEncontradoError(Exception):
    """Excepción lanzada cuando no se encuentra un usuario."""
    pass


class GestorUsuarios:
    """
    Clase principal para gestionar el ciclo de vida de los usuarios.

    Attributes:
        _usuarios: Lista interna que almacena los usuarios registrados.
    """

    def __init__(self):
        self._usuarios: list[dict] = []
        self._validador = ValidadorUsuarios()

    # ------------------------------------------------------------------
    # Registro
    # ------------------------------------------------------------------

    def registrar_usuario(self, nombre: str, edad: str, email: str) -> dict:

        nombre_valido = self._validador.validar_nombre(nombre)
        edad_valida   = self._validador.validar_edad(edad)
        email_valido  = self._validador.validar_email(email)

        if self._email_existe(email_valido):
            raise ValueError(f"El correo '{email_valido}' ya está registrado.")

        usuario = {
            "id":     len(self._usuarios) + 1,
            "nombre": nombre_valido,
            "edad":   edad_valida,
            "email":  email_valido,
        }
        self._usuarios.append(usuario)
        return usuario

    # ------------------------------------------------------------------
    # Listado
    # ------------------------------------------------------------------

    def listar_usuarios(self) -> list[dict]:
        """
        Devuelve todos los usuarios registrados.

        Returns:
            Lista (copia) de diccionarios de usuarios.
        """
        return list(self._usuarios)

    def total_usuarios(self) -> int:
        """Retorna el número total de usuarios registrados."""
        return len(self._usuarios)

    # ------------------------------------------------------------------
    # Búsqueda
    # ------------------------------------------------------------------

    def buscar_por_nombre(self, nombre: str) -> list[dict]:

        termino = nombre.strip().lower()
        return [u for u in self._usuarios if termino in u["nombre"].lower()]

    def buscar_por_email(self, email: str) -> dict:

        email_buscado = email.strip().lower()
        for usuario in self._usuarios:
            if usuario["email"] == email_buscado:
                return usuario
        raise UsuarioNoEncontradoError(
            f"No se encontró ningún usuario con el correo '{email_buscado}'."
        )

    # ------------------------------------------------------------------
    # Helpers privados
    # ------------------------------------------------------------------

    def _email_existe(self, email: str) -> bool:
        return any(u["email"] == email for u in self._usuarios)

"""
Módulo de validaciones para el sistema de usuarios.
Contiene todas las funciones de validación de datos de entrada.
"""


class ValidacionError(Exception):
    """Excepción personalizada para errores de validación."""
    pass


class ValidadorUsuarios:
    """Clase que agrupa las validaciones para datos de usuario."""

    EDAD_MINIMA = 0
    EDAD_MAXIMA = 120

    @staticmethod
    def validar_nombre(nombre: str) -> str:

        if not nombre or not nombre.strip():
            raise ValidacionError("El nombre no puede estar vacío.")

        nombre_limpio = nombre.strip()

        if len(nombre_limpio) < 2:
            raise ValidacionError("El nombre debe tener al menos 2 caracteres.")

        if len(nombre_limpio) > 50:
            raise ValidacionError("El nombre no puede superar los 50 caracteres.")

        if not all(c.isalpha() or c.isspace() for c in nombre_limpio):
            raise ValidacionError("El nombre solo puede contener letras y espacios.")

        return nombre_limpio.title()

    @staticmethod
    def validar_edad(edad_str: str) -> int:

        if not edad_str or not edad_str.strip():
            raise ValidacionError("La edad no puede estar vacía.")

        try:
            edad = int(edad_str.strip())
        except ValueError:
            raise ValidacionError("La edad debe ser un número entero.")

        if edad < ValidadorUsuarios.EDAD_MINIMA:
            raise ValidacionError(f"La edad no puede ser negativa.")

        if edad > ValidadorUsuarios.EDAD_MAXIMA:
            raise ValidacionError(
                f"La edad no puede superar {ValidadorUsuarios.EDAD_MAXIMA} años."
            )

        return edad

    @staticmethod
    def validar_email(email: str) -> str:

        if not email or not email.strip():
            raise ValidacionError("El correo electrónico no puede estar vacío.")

        email_limpio = email.strip().lower()

        if "@" not in email_limpio:
            raise ValidacionError("El correo electrónico debe contener '@'.")

        partes = email_limpio.split("@")
        if len(partes) != 2 or not partes[0] or not partes[1]:
            raise ValidacionError("Formato de correo electrónico inválido.")

        if "." not in partes[1]:
            raise ValidacionError("El dominio del correo no es válido.")

        return email_limpio

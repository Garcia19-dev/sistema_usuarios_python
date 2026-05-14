"""
main.py – Punto de entrada del Sistema Modular de Gestión de Usuarios.

Ejecutar con:
    python main.py
"""

from app.config import configuracion
from app.usuarios import GestorUsuarios
from app.usuarios.validaciones import ValidacionError
from app.usuarios.gestor import UsuarioNoEncontradoError


# ---------------------------------------------------------------------------
# Helpers de presentación
# ---------------------------------------------------------------------------

def separador(caracter: str = "─", ancho: int = 50) -> None:
    print(caracter * ancho)


def encabezado(titulo: str) -> None:
    separador("═")
    print(f"  {titulo}")
    separador("═")


def imprimir_usuario(usuario: dict) -> None:
    print(f"  [{usuario['id']}] {usuario['nombre']}")
    print(f"      Edad  : {usuario['edad']} años")
    print(f"      Email : {usuario['email']}")
    separador()


# ---------------------------------------------------------------------------
# Opciones del menú
# ---------------------------------------------------------------------------

def menu_registrar(gestor: GestorUsuarios) -> None:
    encabezado("REGISTRAR USUARIO")
    try:
        nombre = input("  Nombre completo : ").strip()
        edad   = input("  Edad            : ").strip()
        email  = input("  Correo          : ").strip()

        usuario = gestor.registrar_usuario(nombre, edad, email)
        print(f"\n  ✔  Usuario '{usuario['nombre']}' registrado con éxito (ID {usuario['id']}).")

    except (ValidacionError, ValueError) as err:
        print(f"\n  ✘  Error de validación: {err}")
    except Exception as err:
        print(f"\n  ✘  Error inesperado: {err}")


def menu_listar(gestor: GestorUsuarios) -> None:
    encabezado("LISTADO DE USUARIOS")
    usuarios = gestor.listar_usuarios()

    if not usuarios:
        print("  No hay usuarios registrados aún.")
        return

    print(f"  Total: {gestor.total_usuarios()} usuario(s)\n")
    separador()
    for u in usuarios:
        imprimir_usuario(u)


def menu_buscar_nombre(gestor: GestorUsuarios) -> None:
    encabezado("BUSCAR POR NOMBRE")
    termino = input("  Ingrese el nombre o parte de él: ").strip()

    resultados = gestor.buscar_por_nombre(termino)
    if not resultados:
        print(f"  No se encontraron usuarios con '{termino}'.")
        return

    print(f"\n  Se encontraron {len(resultados)} resultado(s):\n")
    separador()
    for u in resultados:
        imprimir_usuario(u)


def menu_buscar_email(gestor: GestorUsuarios) -> None:
    encabezado("BUSCAR POR EMAIL")
    email = input("  Ingrese el correo electrónico: ").strip()

    try:
        usuario = gestor.buscar_por_email(email)
        print()
        separador()
        imprimir_usuario(usuario)
    except UsuarioNoEncontradoError as err:
        print(f"\n  ✘  {err}")


# ---------------------------------------------------------------------------
# Menú principal
# ---------------------------------------------------------------------------

OPCIONES = {
    "1": ("Registrar usuario",    menu_registrar),
    "2": ("Listar usuarios",      menu_listar),
    "3": ("Buscar por nombre",    menu_buscar_nombre),
    "4": ("Buscar por email",     menu_buscar_email),
    "5": ("Salir",                None),
}


def mostrar_menu() -> None:
    separador("─")
    print("  MENÚ PRINCIPAL")
    separador("─")
    for clave, (descripcion, _) in OPCIONES.items():
        print(f"  {clave}. {descripcion}")
    separador("─")


def main() -> None:
    # Mostrar encabezado con datos de entorno
    encabezado(f"{configuracion.app_name}  v{configuracion.app_version}")
    print(f"  Bienvenido, {configuracion.admin_user}.\n")
    configuracion.mostrar()

    gestor = GestorUsuarios()

    while True:
        print()
        mostrar_menu()
        opcion = input("  Seleccione una opción: ").strip()

        if opcion not in OPCIONES:
            print("  ✘  Opción no válida. Intente de nuevo.")
            continue

        descripcion, accion = OPCIONES[opcion]

        if accion is None:          # opción "Salir"
            separador("═")
            print(f"  Hasta luego. Sistema cerrado correctamente.")
            separador("═")
            break

        accion(gestor)


if __name__ == "__main__":
    main()

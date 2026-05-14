"""
Módulo de configuración del sistema.
Lee las variables de entorno desde el archivo .env usando python-dotenv.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Ruta al archivo .env (sube dos niveles desde app/config/)
BASE_DIR = Path(__file__).resolve().parent.parent.parent
ENV_FILE = BASE_DIR / ".env"

# Cargar variables de entorno
load_dotenv(dotenv_path=ENV_FILE)


class Configuracion:
    """
    Clase que expone la configuración de la aplicación
    leída desde las variables de entorno.
    """

    def __init__(self):
        self.app_name    = os.getenv("APP_NAME", "Sistema Usuarios")
        self.app_version = os.getenv("APP_VERSION", "1.0")
        self.admin_user  = os.getenv("ADMIN_USER", "admin")

    def mostrar(self) -> None:
        """Imprime en consola la configuración cargada."""
        print(f"  Aplicación : {self.app_name}")
        print(f"  Versión    : {self.app_version}")
        print(f"  Admin      : {self.admin_user}")


# Instancia singleton reutilizable en toda la aplicación
configuracion = Configuracion()

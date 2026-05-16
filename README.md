# 🧩 Sistema Modular de Configuración y Gestión de Usuarios

Aplicación de consola en Python que permite registrar, listar y buscar usuarios,
construida con una arquitectura modular, entorno virtual aislado y variables de entorno.

---

## 📁 Estructura del proyecto

```
sistema_usuarios/
│── app/
│   │── __init__.py              # Marca el directorio como paquete Python
│   │── usuarios/
│   │   │── __init__.py          # Expone GestorUsuarios y ValidadorUsuarios
│   │   │── gestor.py            # Lógica de registro, listado y búsqueda
│   │   │── validaciones.py      # Validaciones de nombre, edad y email
│   │
│   │── config/
│       │── __init__.py          # Expone el objeto `configuracion`
│       │── settings.py          # Carga variables de entorno con python-dotenv
│
│── .env                         # Variables de entorno (NO subir a Git)
│── .env.example                 # Plantilla pública de variables de entorno
│── main.py                      # Punto de entrada de la aplicación
│── requirements.txt             # Dependencias del proyecto
│── README.md                    # Esta documentación
```

---

## ⚙️ Requisitos previos

- Python 3.10 o superior
- pip (incluido con Python)

---

## 🚀 Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/sistema_usuarios.git
cd sistema_usuarios
```

### 2. Crear el entorno virtual

**Con `venv` (incluido en Python):**

```bash
python -m venv venv
```

**Con `virtualenv` (alternativa):**

```bash
pip install virtualenv
virtualenv venv
```

### 3. Activar el entorno virtual

| Sistema operativo | Comando |
|---|---|
| **Windows (CMD)** | `venv\Scripts\activate` |
| **Windows (PowerShell)** | `venv\Scripts\Activate.ps1` |
| **Linux / macOS** | `source venv/bin/activate` |

Una vez activado verás el prefijo `(venv)` en tu terminal.

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

**Alternativa con `uv`:**

```bash
pip install uv
uv pip install -r requirements.txt
```

### 5. Configurar variables de entorno

Copia el archivo de ejemplo y edítalo según tus necesidades:

```bash
cp .env.example .env
```

Contenido del `.env`:

```env
APP_NAME=Sistema Usuarios
APP_VERSION=1.0
ADMIN_USER=admin
```

### 6. Ejecutar la aplicación

```bash
python main.py
```

---

## Capturas de pantalla

### Entorno virtual
![entorno virtual](/images/entorno_virtual.png)
---

### Intalacion dependencias
![Intalacion dependencias](/images/insatalacion_dependencias.png)
---

### Ejecucion del proyecto
![ejecucion1](/images/ejecucion1.png)
---
![ejecucion2](/images/ejecucion2.png)
---
![ejecucion3](/images/ejecucion3.png)
---
![ejecucion4](/images/ejecucion4.png)
---
![ejecucion5](/images/ejecucion5.png)
---
![ejecucion6](/images/ejecucion6.png)
---



### Uso de variables de entorno
![Uso de variables de entorno](/images/con_variables_entorno.png)
---


## 📦 Módulos y paquetes

### `app/` — Paquete principal

Agrupa todos los submódulos de la aplicación. El archivo `__init__.py` convierte
la carpeta en un paquete Python importable.

### `app/usuarios/gestor.py`

Contiene la clase `GestorUsuarios` con los métodos:

| Método | Descripción |
|---|---|
| `registrar_usuario(nombre, edad, email)` | Valida y registra un nuevo usuario |
| `listar_usuarios()` | Retorna todos los usuarios registrados |
| `total_usuarios()` | Retorna el conteo total |
| `buscar_por_nombre(nombre)` | Búsqueda parcial por nombre |
| `buscar_por_email(email)` | Búsqueda exacta por correo |

### `app/usuarios/validaciones.py`

Contiene la clase `ValidadorUsuarios` con los métodos estáticos:

| Método | Descripción |
|---|---|
| `validar_nombre(nombre)` | Verifica que no esté vacío y solo tenga letras |
| `validar_edad(edad_str)` | Verifica que sea un entero entre 0 y 120 |
| `validar_email(email)` | Verifica formato básico de correo electrónico |

También define `ValidacionError`, excepción personalizada para errores de validación.

### `app/config/settings.py`

Carga las variables del archivo `.env` usando `python-dotenv` y las expone a través
de la clase `Configuracion`. Se exporta una instancia singleton `configuracion`
lista para importarse en cualquier parte del proyecto.

---

## 🌍 Variables de entorno

Las variables se definen en `.env` y se acceden mediante `python-dotenv`:

```python
from dotenv import load_dotenv
import os

load_dotenv()
app_name = os.getenv("APP_NAME", "Sistema Usuarios")
```

| Variable | Descripción | Valor por defecto |
|---|---|---|
| `APP_NAME` | Nombre de la aplicación | `Sistema Usuarios` |
| `APP_VERSION` | Versión actual | `1.0` |
| `ADMIN_USER` | Nombre del usuario administrador | `admin` |

> ⚠️ **Nunca subas el archivo `.env` a Git.** Usa `.env.example` como plantilla pública.
> Agrega `.env` a tu `.gitignore`.

---

## 🔒 Buenas prácticas aplicadas

- **Modularización**: cada responsabilidad en su propio módulo.
- **Excepciones personalizadas**: `ValidacionError`, `UsuarioNoEncontradoError`.
- **Entorno aislado**: dependencias separadas del sistema mediante `venv`.
- **Variables de entorno**: datos sensibles fuera del código fuente.
- **Docstrings**: todos los módulos, clases y métodos están documentados.

---

## 📝 .gitignore recomendado

```
venv/
__pycache__/
*.pyc
.env
```

---

## 👨‍💻 Autor
Aprendiz: Andres Jaramillo Garcia

## Link del video
https://youtu.be/beKllZMQdqE

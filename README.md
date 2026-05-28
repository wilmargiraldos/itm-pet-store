# Pet Store

Aplicación de consola educativa para practicar conceptos básicos de programación, creada como parte del curso "Fundamentos de programación utilizando herramientas gráficas".

El objetivo de este proyecto es servir como base para practicar conceptos iniciales de desarrollo de software, organización de archivos y ejecución de programas desde la terminal.

## Descripción general

Este repositorio representa una aplicación sencilla de terminal. No está pensado como una solución completa ni como un sistema con características avanzadas. Su propósito es educativo y está enfocado en cubrir lo esencial de un proyecto introductorio.

La aplicación está preparada para ejecutarse mediante Poetry y tiene un punto de entrada principal definido en el paquete del proyecto.

El objetivo de la aplicación es simular el comportamiento de una tienda de mascotas, que ofrece sus servicios a través de una aplicación que se ejecuta en una terminal o consola.

## Requisitos

- Python 3.14 o superior.
- Poetry instalado en el equipo.

## Instalar Poetry

En Windows, la forma recomendada es usar el [instalador oficial](https://python-poetry.org/docs/#installation). Abre PowerShell y ejecuta:

```powershell
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -
```

Si has instalado Python a través de Microsoft Store, reemplaza `py` por `python` en el comando anterior.

Cuando termine, verifica la instalación con:

```powershell
poetry --version
```

Si el comando no se reconoce, asegúrate de que Poetry esté agregado al `PATH` del sistema.

## Usar Poetry en este proyecto

Dentro de la carpeta raíz del proyecto, puedes usar estos comandos básicos:

```powershell
poetry install
```

Este comando crea o actualiza el entorno virtual e instala las dependencias definidas en el proyecto.

```powershell
poetry shell
```

Este comando activa el entorno virtual para trabajar dentro de él.

```powershell
poetry run python --version
```

Este comando ejecuta una instrucción usando el entorno administrado por Poetry.

## Ejecutar la aplicación desde la terminal
## Estructura principal
- [src/pet_store/cli.py](src/pet_store/cli.py#L1): Punto de entrada y lógica de línea de comandos (parsing, flags, --version).
- [src/pet_store/pet_store.py](src/pet_store/pet_store.py#L1): Lógica central de la aplicación (`PetStoreApp`).
- [pyproject.toml](pyproject.toml#L1): Metadatos del proyecto y el entry-point `pet-store = "pet_store.cli:main"`.


Primero instala las dependencias del proyecto:

```powershell
poetry install
```

Luego ejecuta el comando principal:

```powershell
poetry run pet-store
```

En la versión actual esto no muestra un menú ni una interfaz; si no aparece salida, es normal. La aplicación todavía está en una etapa inicial y solo prepara la estructura de entrada.

Si quieres comprobar que el punto de entrada responde, usa la bandera de versión:

```powershell
poetry run pet-store -v
```

También puedes usar la forma larga:

```powershell
poetry run pet-store --version
```

## Formas alternativas de ejecución

Si no quieres usar el comando de Poetry, estas opciones también funcionan:

```powershell
poetry shell
pet-store
```

```powershell
poetry run python -m pet_store.pet_store
```

```powershell
pip install -e .
pet-store
```

En sistemas Unix-like (Linux / macOS), la activación del entorno virtual cambia a algo como `source .venv/bin/activate`.

## Estructura general

```text
pet-store/
├─ pyproject.toml
├─ README.md
└─ src/
   └─ pet_store/
      ├─ __init__.py
      ├─ cli.py
      └─ pet_store.py
└─ tests/
   └─ __init__.py
```

## Notas

Este proyecto está pensado para crecer con el tiempo. En esta etapa solo incluye la base para ejecutar la aplicación desde consola y dejar preparado el punto de entrada para funcionalidad futura.

## Licencia

Este proyecto está distribuido bajo la licencia [MIT](LICENSE).

### Salida de `--version` / `-v`

La aplicación soporta las banderas `--version` y `-v` para mostrar metadatos del proyecto leídos desde `pyproject.toml`. Ejemplo de salida:

```powershell
poetry run pet-store --version
pet-store 0.1.0
Aplicación de consola para practicar conceptos básicos de programación.
Autor(es): Wilmar A. Giraldo Sánchez, Andrea L. Ospina Pérez
```

O usando el alias corto:

```powershell
poetry run pet-store -v
pet-store 0.1.0
Aplicación de consola para practicar conceptos básicos de programación.
Autor(es): Wilmar A. Giraldo Sánchez, Andrea L. Ospina Pérez
```

Nota: la información se obtiene leyendo `pyproject.toml` en tiempo de ejecución, por lo que si cambias la versión o los metadatos en `pyproject.toml`, la salida de `--version` reflejará dichos cambios sin necesidad de editar el código.

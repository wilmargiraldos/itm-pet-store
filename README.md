# Pet Store

Aplicación de consola creada como parte del curso "Fundamentos de programación utilizando herramientas gráficas".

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

>Si has instalado Python a través de Microsoft Store, reemplaza **py** por **python** en el comando anterior..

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

## Ejecutar el script principal

El proyecto incluye un punto de entrada de consola llamado `pet-store`.

Para ejecutarlo, usa:

```powershell
poetry run pet-store
```

También puedes ejecutar el módulo principal directamente con Python dentro del entorno de Poetry:

```powershell
poetry run python -m pet_store.pet_store
```

## Formas alternativas de ejecución

Además de usar `poetry run pet-store`, existen otras maneras comunes de ejecutar la aplicación. A continuación se muestran métodos alternativos y ejemplos en PowerShell (Windows).

- 1) Ejecutar como módulo con Python (`-m`) — recomendado cuando trabajas dentro de un entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate
python -m pet_store.pet_store
```

Este enfoque asegura que Python trate el paquete `pet_store` como un paquete instalado localmente y evita problemas de importación relativos.

- 2) Crear y activar un `venv` manualmente y ejecutar el módulo directamente:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate
python src\pet_store\pet_store.py
```

Nota: Ejecutar el archivo directamente funciona para scripts simples, pero es preferible usar `python -m` para mantener la correcta resolución de paquetes.

- 3) Instalar en modo editable con `pip` y usar el entry point o el módulo:

```powershell
pip install -e .
pet-store
# o
python -m pet_store.pet_store
```

Instalar editable permite ejecutar el comando de consola `pet-store` tal como se documenta, sin Poetry, y facilita el desarrollo porque los cambios en el código fuente se reflejan inmediatamente.

Si trabajas en sistemas Unix-like (Linux / macOS), reemplaza las rutas y la activación de `venv` por las equivalentes (`source .venv/bin/activate`, etc.).

## Estructura general

```text
pet-store/
├─ pyproject.toml
├─ README.md
└─ src/
	└─ pet_store/
		└─ pet_store.py
```

## Notas

Este proyecto está pensado para crecer con el tiempo. En esta etapa solo incluye la base para ejecutar la aplicación desde consola y dejar preparado el punto de entrada para funcionalidad futura.

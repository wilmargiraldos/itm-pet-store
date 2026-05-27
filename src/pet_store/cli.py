"""Herramientas de línea de comandos para Pet Store.

Este módulo concentra las responsabilidades que no pertenecen al núcleo
de la aplicación: lectura de metadatos, parseo de argumentos y salida de
información auxiliar como la versión.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any, Sequence
import tomllib

from pet_store.pet_store import PetStoreApp


def _read_project_metadata() -> dict[str, Any]:
    """Leer los metadatos del proyecto desde `pyproject.toml`.

    Returns:
        dict[str, Any]: Tabla `project` de PEP 621 o `tool.poetry` si
        `project` no está definida. Si el archivo no existe, devuelve un
        diccionario vacío.
    """

    root = Path(__file__).resolve().parents[2]
    pyproject = root / "pyproject.toml"

    try:
        with pyproject.open("rb") as fh:
            data = tomllib.load(fh)
    except FileNotFoundError:
        return {}

    project_section = data.get("project")
    if isinstance(project_section, dict):
        return project_section

    tool_section = data.get("tool")
    if isinstance(tool_section, dict):
        poetry_section = tool_section.get("poetry")
        if isinstance(poetry_section, dict):
            return poetry_section

    return {}


def _format_authors(authors: Any) -> str:
    """Formatear la lista de autores para mostrarla en consola.

    Args:
        authors: Valor almacenado en la clave `authors` del archivo TOML.

    Returns:
        str: Lista de autores separada por comas o una cadena vacía.
    """

    if not isinstance(authors, list) or not authors:
        return ""

    names: list[str] = []
    for author in authors:
        if isinstance(author, dict):
            author_name = author.get("name")
            if isinstance(author_name, str) and author_name:
                names.append(author_name)
        elif isinstance(author, str) and author:
            names.append(author)

    return ", ".join(names)


def print_version() -> int:
    """Mostrar la información de versión del proyecto.

    Returns:
        int: Código de salida `0`.
    """

    meta = _read_project_metadata()
    name = str(meta.get("name", "pet-store"))
    version = str(meta.get("version", "0.0.0"))
    description = meta.get("description")
    authors = _format_authors(meta.get("authors", []))

    print(f"{name} {version}")
    if isinstance(description, str) and description:
        print(description)
    if authors:
        print(f"Autor(es): {authors}")

    return 0


def build_parser() -> argparse.ArgumentParser:
    """Construir el analizador de argumentos de la aplicación.

    Returns:
        argparse.ArgumentParser: Analizador principal del CLI.
    """

    parser = argparse.ArgumentParser(prog="pet-store", add_help=True)
    parser.add_argument(
        "-v", "--version", action="store_true", help="Mostrar la versión y salir"
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Punto de entrada de la interfaz de línea de comandos.

    Args:
        argv: Argumentos de línea de comandos. Si es `None`, se usan los
            argumentos reales recibidos por el proceso.

    Returns:
        int: Código de salida del proceso.
    """

    effective_argv = list(sys.argv[1:] if argv is None else argv)
    parsed = build_parser().parse_args(effective_argv)

    if parsed.version:
        return print_version()

    app = PetStoreApp(argv=tuple(effective_argv))
    return app.run()

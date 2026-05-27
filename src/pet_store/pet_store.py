"""Núcleo de la aplicación Pet Store.

Este módulo contiene la estructura principal de la aplicación y evita
mezclar la lógica del dominio con responsabilidades de consola.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Sequence

# Variables globales para el número de mascotas disponibles en la tienda
num_perros = 10
num_gatos = 8
num_pajaros = 25
animales_totales = num_perros + num_gatos + num_pajaros

_BANNER_LINES = (
    "◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘",
    "◘◘◘◘◘◘◘◘◘◘◘◘◘ Bienvenidos a la Tienda  ◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘",
    "◘◘◘◘◘◘◘◘◘◘◘◘◘ de Mascotas Coco y Milo. ◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘",
    "◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘",
)


@dataclass
class PetStoreApp:
    """Aplicación Pet Store.

    Attributes:
        argv: Argumentos de línea de comandos recibidos por la aplicación.
    """

    argv: Sequence[str] = field(default_factory=tuple)

    def _print_banner(self) -> None:
        """Mostrar el banner de bienvenida de la aplicación."""

        for line in _BANNER_LINES:
            print(line)

    def run(self) -> int:
        """Ejecutar la aplicación.

        Returns:
            int: Código de salida del proceso. `0` indica ejecución correcta.
        """

        self._print_banner()
        return 0


__all__ = ["PetStoreApp"]

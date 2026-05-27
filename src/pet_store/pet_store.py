"""Núcleo de la aplicación Pet Store.

Este módulo contiene la estructura principal de la aplicación y evita
mezclar la lógica del dominio con responsabilidades de consola.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Sequence


@dataclass
class PetStoreApp:
    """Aplicación Pet Store.

    Attributes:
        argv: Argumentos de línea de comandos recibidos por la aplicación.
    """

    argv: Sequence[str] = field(default_factory=tuple)

    def run(self) -> int:
        """Ejecutar la aplicación.

        Returns:
            int: Código de salida del proceso. `0` indica ejecución correcta.
        """

        return 0


__all__ = ["PetStoreApp"]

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
Compras = []
Carrito = []

_BANNER_LINES = (
    "◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘",
    "◘◘◘◘◘◘◘◘◘◘◘◘◘ Bienvenidos a la Tienda  ◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘",
    "◘◘◘◘◘◘◘◘◘◘◘◘◘ de Mascotas Coco y Milo. ◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘",
    "◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘",
)


def mostrar_menu() -> str:
    """Mostrar el menú básico de opciones y devolver la selección del usuario."""

    print()
    print("======================================================================")
    print(" Seleccione la opción que deseas ")
    print(" 1: Conocer cuántos animales tiene la tienda")
    print(" 2: Comprar un animal")
    print(" 3: Mostrar compras")
    print(" 4: Salir del programa")
    return input("Ingrese una opción: ").strip()


def mostrar_inventario() -> None:
    """Mostrar el inventario actual de animales disponibles."""

    print()
    print("Inventario actual de la tienda:")
    print(f"- Perros: {num_perros}")
    print(f"- Gatos: {num_gatos}")
    print(f"- Pájaros: {num_pajaros}")
    print(f"- Total de animales: {animales_totales}")


def comprar_animal() -> None:
    """Punto de entrada inicial para la funcionalidad de compra de animales."""

    return None


def procesar_opcion_menu(opcion: str) -> None:
    """Ejecutar la acción asociada a la opción seleccionada por el usuario."""

    if opcion == "1":
        mostrar_inventario()
    elif opcion == "2":
        comprar_animal()
    elif opcion == "3":
        print("Funcionalidad pendiente de implementación.")
    elif opcion == "4":
        print("Saliendo del programa.")
    else:
        print("Opción no válida.")


@dataclass
class PetStoreApp:
    """Aplicación Pet Store.

    Attributes:
        argv: Argumentos de línea de comandos recibidos por la aplicación.
        nombre: Nombres ingresados por el usuario.
        apellido: Apellidos ingresados por el usuario.
    """

    argv: Sequence[str] = field(default_factory=tuple)
    nombre: str = ""
    apellido: str = ""

    def _print_banner(self) -> None:
        """Mostrar el banner de bienvenida de la aplicación."""

        for line in _BANNER_LINES:
            print(line)

    def _request_user_name(self) -> None:
        """Solicitar al usuario sus nombres y apellidos por separado."""

        self.nombre = input("Ingrese sus nombres: ").strip()
        self.apellido = input("Ingrese sus apellidos: ").strip()

        nombre_completo = f"{self.nombre} {self.apellido}".strip()
        if nombre_completo:
            print(f"Gracias por visitar la tienda de mascotas Coco y Milo, Bienvenido(a): {nombre_completo}")

    def run(self) -> int:
        """Ejecutar la aplicación.

        Returns:
            int: Código de salida del proceso. `0` indica ejecución correcta.
        """

        self._print_banner()
        self._request_user_name()
        opcion = mostrar_menu()
        procesar_opcion_menu(opcion)
        return 0


__all__ = ["PetStoreApp"]

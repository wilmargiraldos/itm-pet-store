"""Núcleo de la aplicación Pet Store.

Este módulo contiene la estructura principal de la aplicación y evita
mezclar la lógica del dominio con responsabilidades de consola.
"""

from __future__ import annotations

from datetime import datetime
from dataclasses import dataclass, field
from typing import Sequence
from pet_store.banner import banner, linea

# Variables globales para el número de mascotas disponibles en la tienda
num_perros = 10
num_gatos = 8
num_pajaros = 25
# num_conejos = 7 (Variable comentada, no se toma en cuenta en el código actual)
animales_totales = num_perros + num_gatos + num_pajaros
Compras: list[tuple[str, str, str]] = []
Carrito: list[str] = []


def mostrar_menu() -> str:
    """Mostrar el menú básico de opciones y devolver la selección del usuario.
    Muestra de forma visual las opciones disponibles en el sistema.
    """

    linea()
    print(" Seleccione la opción que deseas: ")
    print()
    print(" 1: 📊 Conocer cuántos animales tiene la tienda")
    print(" 2: 🛒 Comprar un animal")
    print(" 3: 📋 Mostrar compras")
    print(" 4: ❌ Salir del programa")
    print()
    return input("Ingrese una opción: ").strip()


def mostrar_inventario() -> None:
    """Mostrar el inventario actual de animales disponibles."""

    print()
    banner(["Inventario actual de la tienda",])
    print()
    print(f"- Perros: {num_perros}")
    print(f"- Gatos: {num_gatos}")
    print(f"- Pájaros: {num_pajaros}")
    print(f"- Total de animales: {animales_totales}")


def mostrar_carrito() -> None:
    """Mostrar el contenido actual del carrito de compras."""

    mostrar_carrito_con_sangria()


def mostrar_carrito_con_sangria(mensaje: str = "El contenido de tu carrito es:") -> None:
    """Mostrar el contenido actual del carrito con una sangría simple."""

    print()
    banner([mensaje])
    print()
    if not Carrito:
        print("  - El carrito está vacío.")
        return

    for item in Carrito:
        print(f"  - {item}")


def _normalizar_especie(animal: str) -> str:
    """Convertir la especie ingresada a una forma canónica."""

    if animal == "pájaro":
        return "pajaro"

    return animal


def comprar_animal(nombre_completo: str) -> None:
    """Solicitar animales para compra y permitir ver o terminar el carrito."""

    print()
    banner(["¡Compra tu mascota!",])

    while True:
        print()
        print("Escriba F para terminar, o V para ver el carrito")
        animal = (
            input(
                "¿Qué animal desea comprar en la tienda? (Sólo puede incluir uno de cada especie) "
            )
            .strip()
            .lower()
        )

        if animal in {"f", "v"}:
            if animal == "f":
                mostrar_carrito_con_sangria("¡Compra finalizada! - Resumen de tu carrito:")
                break

            mostrar_carrito()
            continue

        if animal in {"perro", "gato", "pajaro", "pájaro"}:
            especie = _normalizar_especie(animal)

            if especie in Carrito:
                print("Ese animal ya se encuentra en tu carrito de compras")
                mostrar_carrito_con_sangria()
                continue

            Carrito.append(especie)
            print(f"{especie.capitalize()} agregado al carrito.")
            print("Escriba F para terminar, o V para ver el carrito")
            continue

        print("Entrada no válida. Escriba F para terminar, o V para ver el carrito")

    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    for mascota in Carrito:
        Compras.append((nombre_completo, mascota, fecha_actual))


def mostrar_compras() -> None:
    """Mostrar el listado de compras realizadas."""

    print()
    banner(["Listado de compras realizadas",])
    print()
    for compra in Compras:
        print(f"  {compra[0]}  compró {compra[1]}  en {compra[2]}")


def procesar_opcion_menu(opcion: str, nombre_completo: str) -> bool:
    """Ejecutar la acción asociada a la opción seleccionada por el usuario.

    Returns:
        bool: `True` si la aplicación debe salir, `False` en caso contrario.
    """

    if opcion == "1":
        mostrar_inventario()
        return False
    elif opcion == "2":
        comprar_animal(nombre_completo)
        return False
    elif opcion == "3":
        mostrar_compras()
        return False
    elif opcion == "4":
        banner(["Saliendo del programa.", "¡Gracias por visitarnos!",])
        return True
    else:
        print("Opción no válida.")
        return False


@dataclass
class PetStoreApp:
    """Aplicación Pet Store.

    Attributes:
        argv: Argumentos de línea de comandos recibidos por la aplicación.
        nombre: Nombres ingresados por el usuario.
        apellido: Apellidos ingresados por el usuario.
    """

    store_name: str = "Loki's Pet Store"
    argv: Sequence[str] = field(default_factory=tuple)
    nombre: str = ""
    apellido: str = ""

    def _print_banner(self) -> None:
        """Mostrar el banner de bienvenida de la aplicación."""
        print()
        banner([
            self.store_name,
            "Tienda de Mascotas",
        ])

    def _request_user_name(self) -> None:
        """Solicitar al usuario sus nombres y apellidos por separado."""

        print()
        self.nombre = input("👤 Ingrese sus nombres: ").strip()
        self.apellido = input("👤 Ingrese sus apellidos: ").strip()

        nombre_completo = f"{self.nombre} {self.apellido}".strip()
        if nombre_completo:
            print()
            print(
                f"Gracias por visitar la tienda de mascotas {self.store_name}, Bienvenido(a): ✨ {nombre_completo}"
            )

    def run(self) -> int:
        """Ejecutar la aplicación.

        Returns:
            int: Código de salida del proceso. `0` indica ejecución correcta.
        """

        self._print_banner()
        self._request_user_name()
        nombre_completo = f"{self.nombre} {self.apellido}".strip()
        while True:
            opcion = mostrar_menu()
            if procesar_opcion_menu(opcion, nombre_completo):
                break
        return 0


__all__ = ["PetStoreApp"]

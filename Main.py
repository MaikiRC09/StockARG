"""Punto de entrada: decide si abrir menú o login."""

from SesionPersistente import cargar_sesion
from Login import login, splash_screen
from Menu import crear_menu
import Sesion
import tkinter as tk


def main():
    """Carga sesión persistente y abre la UI correspondiente."""
    cargar_sesion()
    if Sesion.usuario_actual:
        crear_menu()
    else:
        splash_screen()


if __name__ == "__main__":
    main()



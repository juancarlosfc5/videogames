# modulo de utilidades para manipulacion de consola
import os
import sys

def clear_screen(): # Función borrar pantalla identificando el sistema operativo
    if sys.platform == "linux" or sys.platform == "darwin":
        os.system("clear")
    else:
        os.system("cls")

def pause_screen(): # Función pausar pantalla identificando el sistema operativo
    if sys.platform == "linux" or sys.platform == "darwin":
        x = input("Presione una tecla para continuar...")
    else:
        os.system("pause")
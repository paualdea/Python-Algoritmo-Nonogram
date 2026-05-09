"""
Clase principal main.py
"""

# IMPORTS
import sys
import json
from nonogram.tablero import Tablero

def cargar_pistas(json_pistas):
    """
    Función que lee el .json de la raíz para obtener las pistas para rellenar.
    """
    try:
        # Usamos with open() para abrirlo de forma segura
        with open(json_pistas, 'r', encoding='utf-8') as archivo:
            # Devolvemos el json cargado
            return json.load(archivo)
    except FileNotFoundError:
        print("\nError al abrir el archivo JSON")
        # Salimos del programa con código de error
        sys.exit(1)

def main():
    """
    Función principal que crea los objetos y ejecuta funciones para solucionar un Nonograma.
    """
    print("\n\t\t.:SOLUCIONADOR DE NONOGRAMAS:.")

    # Definimos el fichero que contiene las pistas del tablero
    ruta_fichero = "pistas.json"

    # Cargamos el fichero JSON
    pistas = cargar_pistas(ruta_fichero)

    # Creamos un tablero añadiendo las pistas parseadas del JSON
    tablero = Tablero(pistas['filas'], pistas['columnas'])

    # Mostramos el tablero creado al inicio
    print("\n\t.:TABLERO ACTUAL:.\n")
    tablero.mostrar_tablero()


# Inicio del programa
if __name__ == "__main__":
    main()
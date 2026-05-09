

class Tablero:
    """Define la estructura del tablero con sus casillas"""

    def __init__(self, pistas_filas, pistas_columnas):
        """Constructor de la clase"""

        self.pistas_filas = pistas_filas
        self.pistas_columnas = pistas_columnas

        # Definimos la dimensión del tablero
        self.filas = len(pistas_filas)
        self.columnas = len(pistas_columnas)

        # Definimos el tablero y lo rellenamos de 0 (casilla vacía)
        self.tablero = []

        # Creamos un doble bucle for para recorrer las filas y columnas
        for fila in range(self.filas):
            # Definimos la fila actual de la iteración
            fila_actual = []

            # Recorremos cada columna y añadimos un 0
            for columna in range(self.columnas):
                fila_actual.append(0)

            # Guardamos la lista dentro de la lista tablero
            self.tablero.append(fila_actual)

    def mostrar_tablero(self):
        """Función que imprime el estado actual del tablero"""
        for fila in self.tablero:
            print(f"\t{fila}")


    # ==========================================
    # MÉTODOS DE ACCESO (Helpers para el Solver)
    # ==========================================

    def obtener_fila(self, indice):
        """Devuelve el estado actual de una fila específica."""
        pass

    def obtener_columna(self, indice):
        """Devuelve el estado actual de una columna específica."""
        pass

    def actualizar_fila(self, indice, nueva_fila):
        """Sobrescribe una fila entera con nuevos datos deducidos."""
        pass

    def actualizar_columna(self, indice, nueva_columna):
        """Sobrescribe una columna entera con nuevos datos deducidos."""
        pass

    # ==========================================
    # MÉTODOS DE ESTADO
    # ==========================================

    def esta_resuelto(self) -> bool:
        """Comprueba si ya no quedan casillas vacías (0) en el tablero."""
        pass



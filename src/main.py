import sys

from io_utils import leer_entrada, leer_contrataciones, letra
from cableado import cableado_optimo
from ruta import ruta_mas_corta
from flujo import flujo_maximo
from centrales import poligonos_voronoi, central_mas_cercana


#funcion main: complejidad O(N! + N^2 * (F + 1) + n^3 + C * n^2), suma de las cuatro partes y C consultas para n centrales
def main():
    if len(sys.argv) not in (2, 3):
        print("Uso: python3 src/main.py <archivo_de_entrada> [archivo_de_contrataciones]")
        sys.exit(1)

    n, distancias, capacidades, centrales = leer_entrada(sys.argv[1])

    # Parte 1: cableado con fibra optica
    for origen, destino in cableado_optimo(distancias):
        print(f"({letra(origen)},{letra(destino)})")

    # Parte 2: ruta del repartidor
    ruta = ruta_mas_corta(distancias)
    if ruta is None:
        print("No existe ruta")
    else:
        print(" ".join(letra(colonia) for colonia in ruta))

    # Parte 3: flujo maximo de A a la ultima colonia
    print(flujo_maximo(capacidades, 0, n - 1))

    # Parte 4: regiones de Voronoi y consultas opcionales
    poligonos = poligonos_voronoi(centrales)
    for poligono in poligonos:
        print("[" + ", ".join(f"({x:.2f},{y:.2f})" for x, y in poligono) + "]")

    if len(sys.argv) == 3:
        for punto in leer_contrataciones(sys.argv[2]):
            indice = central_mas_cercana(centrales, poligonos, punto)
            cx, cy = centrales[indice]
            print(f"({punto[0]},{punto[1]}) -> ({cx},{cy})")


if __name__ == "__main__":
    main()

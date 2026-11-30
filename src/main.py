import sys

from io_utils import leer_entrada, letra
from cableado import cableado_optimo
from ruta import ruta_mas_corta
from flujo import flujo_maximo


#funcion main: complejidad O(N!), porque la ruta con ramificacion y poda domina sobre la lectura O(N^2), Prim O(N^2) y Ford-Fulkerson O(N^2 * F)
def main():
    if len(sys.argv) < 2:
        print("Uso: python3 src/main.py <archivo_de_entrada>")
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


if __name__ == "__main__":
    main()

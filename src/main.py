import sys

from io_utils import leer_entrada, letra
from cableado import cableado_optimo
from ruta import ruta_mas_corta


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


if __name__ == "__main__":
    main()

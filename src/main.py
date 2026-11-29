import sys

from io_utils import leer_entrada, letra
from cableado import cableado_optimo


def main():
    if len(sys.argv) < 2:
        print("Uso: python3 src/main.py <archivo_de_entrada>")
        sys.exit(1)

    n, distancias, capacidades, centrales = leer_entrada(sys.argv[1])

    # Parte 1: cableado con fibra optica
    for origen, destino in cableado_optimo(distancias):
        print(f"({letra(origen)},{letra(destino)})")


if __name__ == "__main__":
    main()

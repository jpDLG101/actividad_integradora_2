#funcion leer_entrada: complejidad O(N^2), porque lee una sola vez las dos matrices de N x N y la lista de centrales
def leer_entrada(path: str) -> tuple[int, list[list[int]], list[list[int]], list[tuple[int, int]]]:
    with open(path, "r", encoding="utf-8") as archivo:
        lineas = [linea.strip() for linea in archivo if linea.strip() != ""]

    n = int(lineas[0])
    distancias = [[int(valor) for valor in lineas[1 + i].split()] for i in range(n)]
    capacidades = [[int(valor) for valor in lineas[1 + n + i].split()] for i in range(n)]

    centrales = []
    for linea in lineas[1 + 2 * n:]:
        x, y = linea.replace("(", "").replace(")", "").split(",")
        centrales.append((int(x), int(y)))

    return n, distancias, capacidades, centrales


#funcion letra: complejidad O(1), porque solo convierte el indice a su letra con su codigo ASCII
def letra(i: int) -> str:
    return chr(ord("A") + i)

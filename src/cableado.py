INFINITO = float("inf")


#funcion cableado_optimo: complejidad O(N^2), porque en cada uno de los N pasos busca en O(N) la colonia mas barata por conectar y luego actualiza en O(N) los costos de sus vecinas
def cableado_optimo(distancias: list[list[int]]) -> list[tuple[int, int]]:
    n = len(distancias)
    if n == 0:
        return []

    conectado = [False] * n
    costo = [INFINITO] * n
    padre = [-1] * n
    costo[0] = 0
    arcos = []

    for _ in range(n):
        # avaro: escoger la colonia sin conectar que sale mas barato unir al cableado
        actual = -1
        for colonia in range(n):
            if not conectado[colonia] and costo[colonia] != INFINITO:
                if actual == -1 or costo[colonia] < costo[actual]:
                    actual = colonia
        if actual == -1:
            break  # las colonias que faltan no tienen forma de conectarse

        conectado[actual] = True
        if padre[actual] != -1:
            arcos.append((min(padre[actual], actual), max(padre[actual], actual)))

        for vecina in range(n):
            distancia = distancias[actual][vecina]
            if distancia > 0 and not conectado[vecina] and distancia < costo[vecina]:
                costo[vecina] = distancia
                padre[vecina] = actual

    return arcos

#Complejidad total del algoritmo: O(N^2), N pasos y en cada uno se recorre una fila de la matriz de adyacencias

#funcion buscar_camino: complejidad O(N^2), porque el DFS visita cada colonia a lo mas una vez y por cada una recorre su fila de la matriz residual
def buscar_camino(residual: list[list[int]], fuente: int, destino: int) -> list[int] | None:
    n = len(residual)
    padre = [-1] * n
    visitado = [False] * n
    visitado[fuente] = True
    pila = [fuente]

    while pila:
        actual = pila.pop()
        if actual == destino:
            return padre
        for vecina in range(n):
            # solo se avanza por aristas donde todavia cabe mas flujo
            if not visitado[vecina] and residual[actual][vecina] > 0:
                visitado[vecina] = True
                padre[vecina] = actual
                pila.append(vecina)

    return None


#funcion flujo_maximo: complejidad O(N^2 * F), porque cada camino aumentante cuesta O(N^2) en encontrarse y aumenta el flujo en al menos 1, asi que hay a lo mas F caminos, con F el flujo maximo
def flujo_maximo(capacidades: list[list[int]], fuente: int, destino: int) -> int:
    if fuente == destino:
        return 0

    # copia para no modificar la matriz original; aqui se guardan las capacidades residuales
    residual = [fila[:] for fila in capacidades]
    flujo = 0

    padre = buscar_camino(residual, fuente, destino)
    while padre is not None:
        # cuello de botella: la menor capacidad residual del camino
        cuello = float("inf")
        v = destino
        while v != fuente:
            u = padre[v]
            cuello = min(cuello, residual[u][v])
            v = u

        # restar en el sentido del camino y sumar en el contrario para poder deshacer flujo despues
        v = destino
        while v != fuente:
            u = padre[v]
            residual[u][v] -= cuello
            residual[v][u] += cuello
            v = u

        flujo += cuello
        padre = buscar_camino(residual, fuente, destino)

    return flujo

#Complejidad total del algoritmo: O(N^2 * F), Ford-Fulkerson con DFS sobre la matriz de adyacencias

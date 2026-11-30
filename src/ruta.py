INFINITO = float("inf")


#funcion ruta_mas_corta: complejidad O(N!), porque en el peor caso prueba todas las permutaciones de colonias desde A; la poda descarta las ramas que ya cuestan igual o mas que la mejor ruta encontrada
def ruta_mas_corta(distancias: list[list[int]]) -> list[int] | None:
    n = len(distancias)
    if n == 0:
        return None

    visitado = [False] * n
    camino = [0]
    visitado[0] = True
    mejor_costo = INFINITO
    mejor_ruta = None

    #funcion explorar: complejidad O(N!), porque desde cada colonia intenta todas las colonias que faltan por visitar, marcando al bajar y desmarcando al regresar
    def explorar(actual: int, costo: int) -> None:
        nonlocal mejor_costo, mejor_ruta

        # poda: esta rama ya no puede mejorar la mejor ruta encontrada
        if costo >= mejor_costo:
            return

        if len(camino) == n:
            # ya se visitaron todas las colonias, cerrar el ciclo regresando a A si hay arista
            regreso = distancias[actual][0]
            if regreso > 0 and costo + regreso < mejor_costo:
                mejor_costo = costo + regreso
                mejor_ruta = camino + [0]
            return

        for vecina in range(n):
            distancia = distancias[actual][vecina]
            if distancia > 0 and not visitado[vecina]:
                visitado[vecina] = True
                camino.append(vecina)
                explorar(vecina, costo + distancia)
                camino.pop()
                visitado[vecina] = False

    explorar(0, 0)
    return mejor_ruta

#Complejidad total del algoritmo: O(N!), ramificacion y poda sobre las rutas que empiezan en A

EPSILON = 1e-9


#funcion orientacion: complejidad O(1), porque calcula un solo producto cruz
def orientacion(p, q, r) -> float:
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


#funcion poligonos_voronoi: complejidad O(n^3), porque recorta n regiones con n mediatrices y cada region tiene O(n) vertices
def poligonos_voronoi(centrales) -> list[list[tuple[float, float]]]:
    if not centrales:
        return []

    x0 = min(x for x, y in centrales) - 100
    x1 = max(x for x, y in centrales) + 100
    y0 = min(y for x, y in centrales) - 100
    y1 = max(y for x, y in centrales) + 100
    caja = [(float(x0), float(y0)), (float(x1), float(y0)),
            (float(x1), float(y1)), (float(x0), float(y1))]
    poligonos = []

    for i, (xi, yi) in enumerate(centrales):
        poligono = caja[:]
        for j, (xj, yj) in enumerate(centrales):
            if i == j or (xi, yi) == (xj, yj):
                continue  # centrales repetidas comparten region; gana el indice menor

            medio = ((xi + xj) / 2, (yi + yj) / 2)
            extremo = (medio[0] - (yj - yi), medio[1] + (xj - xi))
            recortado = []
            for k, p in enumerate(poligono):
                q = poligono[(k + 1) % len(poligono)]
                lado_p = orientacion(medio, extremo, p)
                lado_q = orientacion(medio, extremo, q)
                if lado_p >= 0:
                    recortado.append(p)
                # Si un vertice esta sobre la recta, ya se conserva una sola vez.
                if (lado_p > 0 and lado_q < 0) or (lado_p < 0 and lado_q > 0):
                    t = lado_p / (lado_p - lado_q)
                    recortado.append((p[0] + t * (q[0] - p[0]),
                                      p[1] + t * (q[1] - p[1])))
            poligono = recortado
        poligonos.append(poligono)

    return poligonos


#funcion central_mas_cercana: complejidad O(n^2), porque revisa hasta n poligonos con O(n) aristas; el respaldo por distancias cuesta O(n)
def central_mas_cercana(centrales, poligonos, punto) -> int:
    if not centrales:
        raise ValueError("Se necesita al menos una central para consultar contrataciones")
    if len(centrales) != len(poligonos):
        raise ValueError("Debe haber un poligono por central")

    for i, poligono in enumerate(poligonos):
        if len(poligono) < 3:
            continue
        dentro = True
        frontera = False
        for k, a in enumerate(poligono):
            b = poligono[(k + 1) % len(poligono)]
            # Tolerancia a errores de redondeo de los vertices calculados.
            tolerancia = EPSILON * max(1, abs(b[0] - a[0]) + abs(b[1] - a[1]))
            lado = orientacion(a, b, punto)
            if lado < -tolerancia:
                dentro = False
                break
            if abs(lado) <= tolerancia:
                frontera = True
        if dentro:
            if frontera:
                break  # confirmar por distancias los empates y el redondeo en fronteras
            return i

    # Fuera de la caja o en una frontera: comparar sin raiz cuadrada ni tolerancia.
    mejor = 0
    distancia_mejor = (punto[0] - centrales[0][0]) ** 2 + (punto[1] - centrales[0][1]) ** 2
    for i in range(1, len(centrales)):
        distancia = (punto[0] - centrales[i][0]) ** 2 + (punto[1] - centrales[i][1]) ** 2
        if distancia < distancia_mejor:
            mejor = i
            distancia_mejor = distancia
    return mejor

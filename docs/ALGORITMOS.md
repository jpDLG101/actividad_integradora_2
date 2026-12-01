# Algoritmos

## 1. Cableado óptimo con Prim (Parte 1)

**Problema:** conectar todas las colonias con fibra óptica usando la menor cantidad de kilómetros de cable, de forma que cualquier par de colonias pueda compartir información. Es buscar el **árbol de expansión mínima** del grafo de distancias.

**Idea:** Prim es un algoritmo **avaro**. Empieza con una sola colonia (`A`) conectada y, en cada paso, agrega la arista más barata que une una colonia ya conectada con una que todavía no lo está. Nunca forma ciclos porque siempre conecta una colonia nueva, y la decisión avara siempre lleva al óptimo: la arista más barata que cruza entre "conectadas" y "sin conectar" pertenece a algún árbol mínimo.

**Cómo funciona:**
1. `costo[v]` guarda lo más barato que cuesta unir la colonia `v` al cableado y `padre[v]` desde qué colonia. Al inicio `costo[A] = 0` y el resto es infinito.
2. Repetir `N` veces: escoger la colonia sin conectar con menor `costo`, marcarla como conectada y guardar el arco `(padre, colonia)`.
3. Revisar su fila de la matriz: si una vecina sin conectar queda más barata desde aquí, actualizar su `costo` y su `padre`.
4. Una distancia `0` fuera de la diagonal no es arista. Si ninguna colonia restante se puede alcanzar, el ciclo termina antes.

**Ejemplo (entrada del enunciado):** desde `A`, lo más barato es `B` (16). Desde `{A, B}`, `C` cuesta 18 (vía `B`) y `D` 21 (vía `B`); entra `C`. Desde `{A, B, C}`, `D` cuesta 7 (vía `C`). Resultado: `(A,B)`, `(B,C)`, `(C,D)`, con 41 km en total.

**Complejidad:** O(N²) tiempo, porque hay `N` pasos y en cada uno se recorre una fila de la matriz para escoger y otra para actualizar. Con matriz de adyacencias no se gana nada con una fila de prioridad, ya que de todos modos hay que leer las `N²` celdas. Espacio auxiliar O(N) para `costo`, `padre` y `conectado`.

## 2. Ruta del repartidor con ramificación y poda (Parte 2)

**Problema:** encontrar la ruta más corta que visite cada colonia exactamente una vez y regrese a la colonia de origen (`A`). Es el **problema del viajero**: no se conoce un algoritmo eficiente, así que hay que explorar las rutas posibles, pero sin revisar las que ya se sabe que no pueden ganar.

**Idea:** backtracking igual que en el laberinto de la actividad 1.3. Desde `A` se avanza a una colonia no visitada, se marca, se sigue explorando y al regresar se desmarca para probar la siguiente. La **poda** consiste en abandonar una rama en cuanto su costo acumulado ya es mayor o igual al de la mejor ruta encontrada: como todas las distancias son positivas, agregar más colonias solo la puede hacer más cara.

**Cómo funciona:**
1. `visitado[]` y `camino[]` guardan la ruta parcial; `mejor_costo` empieza en infinito y `mejor_ruta` en `None`.
2. `explorar(actual, costo)`: si `costo >= mejor_costo`, se poda la rama.
3. Si ya se visitaron las `N` colonias, se cierra el ciclo con la arista `actual -> A`, solo si existe. Si el costo total es **estrictamente menor** que el mejor, se guarda la ruta.
4. Si no, se prueban las vecinas en orden `A, B, C, ...` que no estén visitadas y cuya distancia no sea `0`: se marca, se llama `explorar` y se desmarca al regresar.
5. Si al final `mejor_ruta` sigue en `None`, no existe ruta.

Explorar en orden alfabético y actualizar solo con `<` hace que, en un empate, gane la primera ruta encontrada.

**Ejemplo (entrada del enunciado):** la primera rama completa es `A B C D A` = 16 + 18 + 7 + 32 = 73, que queda como la mejor. `A B D C A` llega a 89 y se descarta. `A C B` ya cuesta 63 y al sumar `D` llega a 84 >= 73, así que se poda antes de cerrar el ciclo; lo mismo pasa con `A C D B` (73 >= 73). `A D B C A` llega a 116 y se descarta. `A D C B A` también cuesta 73, pero como no es menor, se queda la primera. Resultado: `A B C D A`.

**Complejidad:** O(N!) tiempo en el peor caso, porque desde `A` se pueden ordenar las otras `N - 1` colonias de (N - 1)! formas y en cada nodo del árbol se recorre una fila de `N` colonias. La poda no cambia el peor caso, pero en la práctica recorta muchas ramas. Espacio auxiliar O(N) para `visitado`, `camino` y la pila de recursión.

## 3. Flujo máximo con Ford-Fulkerson (Parte 3)

**Problema:** calcular la cantidad máxima de información que se puede mandar del nodo inicial (`A`) al nodo final (la última colonia), sin pasar la capacidad de ninguna conexión. La matriz es **dirigida**: lo que cabe de `i` a `j` puede ser distinto de lo que cabe de `j` a `i`.

**Idea:** Ford-Fulkerson, como en los apuntes de clase. Mientras exista un **camino aumentante** (un camino de la fuente al destino donde todavía cabe flujo en cada arista), se manda por él tanto como permita su arista más chica. Las capacidades se manejan en una **matriz residual**: al mandar flujo por `u -> v` se resta en `residual[u][v]` y se suma en `residual[v][u]`, lo que permite "deshacer" flujo después si conviene mandarlo por otro lado.

**Cómo funciona:**
1. `residual` es una copia de `capacidades`, así la matriz original no se modifica.
2. `buscar_camino` hace un DFS con una pila desde la fuente, avanzando solo por aristas con `residual > 0`, y devuelve el arreglo `padre` para reconstruir el camino, o `None` si el destino ya no se alcanza.
3. Se recorre el camino de regreso con `padre` para encontrar el **cuello de botella** (la menor capacidad residual).
4. Se recorre otra vez: `residual[u][v] -= cuello` y `residual[v][u] += cuello`. El cuello se suma al flujo total.
5. Se repite hasta que no haya camino. Si desde el inicio no hay camino de `A` a la última colonia, el flujo es `0`.

**Ejemplo (entrada del enunciado):** el DFS saca de la pila la última vecina que metió, así que prueba primero las colonias de mayor índice. Encuentra estos caminos:

| Camino | Cuello de botella |
|---|---|
| `A -> D` | 18 |
| `A -> C -> D` | 12 |
| `A -> B -> D` | 32 |
| `A -> B -> C -> D` | 16 |

Total: 18 + 12 + 32 + 16 = 78. Después de eso todas las aristas que salen de `A` quedan en 0 (48 + 12 + 18 = 78), así que no hay más caminos.

**Complejidad:** O(N² · F) tiempo para los aumentos, donde `F` es el valor del flujo máximo. Cada DFS cuesta O(N²) porque visita cada colonia a lo más una vez y recorre su fila de la matriz, y cada camino aumenta el flujo en al menos 1 (las capacidades son enteras), así que hay a lo más `F` caminos. Incluyendo la copia inicial y la última búsqueda fallida, la cota es O(N² · (F + 1)), incluso cuando `F = 0`. Espacio auxiliar O(N²) por la matriz residual.

## 4. Centrales con diagramas de Voronoi (Parte 4)

**Problema:** decidir qué central está más cerca geográficamente de una nueva contratación. No se supone una central por colonia. En esta parte `n` cuenta centrales y `C` cuenta consultas, mientras que `N` sigue contando las colonias de las matrices.

**Idea:** construir una región de Voronoi para cada central. Cada región contiene los puntos que están igual o más cerca de esa central que de todas las demás. La mediatriz entre dos centrales divide el plano en dos semiplanos: se conserva el lado donde está la central de la región. La intersección de todos esos semiplanos es convexa. Para obtener polígonos finitos, se recorta dentro de la caja que amplía 100 unidades los mínimos y máximos de las coordenadas.

El producto cruz `orientacion(p,q,r) = (qx-px)(ry-py) - (qy-py)(rx-px)` indica izquierda si es positivo, derecha si es negativo y colinealidad si es cero. La mediatriz dirigida del punto medio `m` hacia `m + (-(yj-yi), xj-xi)` deja la central `i` a la izquierda.

**Cómo funciona:**
1. Calcular la caja y ordenar sus vértices en sentido antihorario: abajo izquierda, abajo derecha, arriba derecha y arriba izquierda.
2. Para cada central `i`, empezar una copia de la caja y recorrer las otras centrales `j`. Si las coordenadas coinciden, se omite ese recorte porque comparten región.
3. Calcular el punto medio y la dirección de la mediatriz. Recorrer cada arista `p -> q` del polígono y conservar `p` si su orientación es mayor o igual a cero.
4. Si las orientaciones tienen signos opuestos, insertar la intersección. Con `s_p` y `s_q` como orientaciones, `t = s_p / (s_p - s_q)` y la intersección es `p + t(q-p)`. Un vértice que ya está sobre la recta se conserva sin duplicarlo.
5. Guardar la región de `i` después de todos los recortes. El orden antihorario se conserva porque se recorren las aristas en su orden original.
6. Para una contratación, recorrer los polígonos y verificar que quede a la izquierda de todas las aristas. Una tolerancia escalada por el tamaño de la arista absorbe el error de redondeo.
7. Si está fuera de la caja o en una frontera numéricamente ambigua, confirmar con distancias al cuadrado. Se actualiza la mejor central solo con `<`, para que en empate gane el índice menor.

**Ejemplo (entrada del enunciado):** las centrales son `(200,500)`, `(300,100)`, `(450,150)` y `(520,480)`. La caja va de `(100,0)` a `(620,600)`. Al recortarla con las mediatrices se obtienen los cuatro polígonos de `ESPECIFICACION.md`. La contratación `(480,400)` pertenece a la cuarta región y se conecta a `(520,480)`; su distancia al cuadrado es 8,000. La contratación `(150,150)` pertenece a la segunda y se conecta a `(300,100)`; su distancia al cuadrado es 25,000. Ninguna otra central está más cerca en esos casos.

**Complejidad de construcción:** O(n³) tiempo: `n` regiones, hasta `n - 1` mediatrices por región y hasta O(n) vértices en cada recorte. Un recorte de un polígono convexo por un semiplano agrega a lo más un vértice neto; por eso la caja inicial de cuatro vértices llega a O(n). Espacio auxiliar O(n) para la región en proceso y el recorte, sin contar la salida. Con la cota por región, los polígonos almacenados ocupan hasta O(n²).

**Complejidad de consulta:** O(n²) tiempo en el peor caso, porque puede revisar `n` polígonos de hasta O(n) aristas; el respaldo por distancias cuesta O(n) y no cambia la cota. Espacio auxiliar O(1). Construir una vez y resolver `C` contrataciones cuesta O(n³ + C · n²). `orientacion` cuesta O(1).

## Resumen

El espacio auxiliar no incluye los datos de entrada ni los resultados devueltos. En particular, las matrices de entrada ya ocupan O(N²).

| Algoritmo | Problema que resuelve | Tiempo | Espacio auxiliar |
|---|---|---|---|
| Prim | Cableado mínimo | O(N²) | O(N) |
| Ramificación y poda | Ruta del repartidor | O(N!), peor caso | O(N) |
| Ford-Fulkerson con DFS | Flujo máximo entero F | O(N² · (F + 1)) | O(N²) |
| Voronoi por recortes | Regiones y C consultas de central | O(n³ + C · n²) | O(n), más salida de hasta O(n²) |

El programa completo tarda O(N! + N² · (F + 1) + n³ + C · n²). La parte dominante depende de `N`, `n`, `F` y `C`; no siempre es la ruta.

## Notas de posiciones
Internamente las colonias son índices 0-indexed; se convierten a letras (`0 -> A`) solo al imprimir.

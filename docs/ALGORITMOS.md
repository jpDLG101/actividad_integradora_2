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

## Notas de posiciones
Internamente las colonias son índices 0-indexed; se convierten a letras (`0 -> A`) solo al imprimir.

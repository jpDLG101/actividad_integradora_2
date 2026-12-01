# Especificación

## Ejecución
Desde la raíz del repositorio:

```bash
python3 src/main.py examples/entrada1.txt
```

El archivo de entrada se recibe como primer argumento (`sys.argv[1]`).

Requiere Python 3.10 o superior. Para consultar nuevas contrataciones:

```bash
python3 src/main.py examples/entrada1.txt examples/contrataciones1.txt
```

El segundo archivo es opcional (`sys.argv[2]`) y contiene un par de coordenadas enteras `(x,y)` por línea. Se toleran espacios y líneas en blanco. Un archivo sin pares no agrega líneas a la salida.

## Entrada
En este orden (se toleran líneas en blanco y espacios extra):

1. Un entero `N`: número de colonias.
2. Matriz `N x N` de distancias en km entre colonias (grafo ponderado).
3. Matriz `N x N` de capacidades máximas de transmisión de datos entre la colonia `i` y la `j`.
4. Lista de pares `(x,y)`: ubicación de las centrales en el plano.

Ejemplo (`examples/entrada1.txt`):

```text
4

 0 16 45 32
16  0 18 21
45 18  0  7
32 21  7  0

 0 48  12  18
52  0 42 32
18 46  0 56
24 36 52  0

(200,500)
(300,100)
(450,150)
(520,480)
```

Las colonias se nombran con letras: la primera es `A`, la segunda `B`, etc.

## Salida (en este orden)

### Parte 1: cableado con fibra óptica
Lista de arcos `(A,B)`, uno por línea, que conectan todas las colonias con la menor cantidad de km. Se imprimen en el orden en que Prim los agrega empezando en `A`, con la letra menor primero dentro del par.

### Parte 2: ruta del repartidor
Una línea con la ruta más corta que visita cada colonia exactamente una vez y regresa al origen (`A`), con letras separadas por espacio. Si hay empate, se reporta la primera encontrada explorando las colonias en orden `A, B, C, ...`. Si no existe ruta: `No existe ruta`.

### Parte 3: flujo máximo
Una línea con el valor del flujo máximo de información del nodo inicial (`A`) al nodo final (la última colonia).

### Parte 4: centrales
Un polígono de Voronoi por central, uno por línea, en el orden de entrada, con vértices en sentido antihorario y 2 decimales: `[(x1,y1), (x2,y2), ...]`. Las regiones se recortan con la caja de `(min_x - 100, min_y - 100)` a `(max_x + 100, max_y + 100)` de las centrales.

Si se pasa un segundo archivo con nuevas contrataciones (un par `(x,y)` por línea), después de los polígonos se imprime una línea por contratación: `(x,y) -> (cx,cy)` con su central más cercana.

### Salida esperada del ejemplo completo

```text
(A,B)
(B,C)
(C,D)
A B C D A
78
[(366.88,600.00), (100.00,600.00), (100.00,262.50), (311.54,315.38), (350.84,343.46)]
[(100.00,0.00), (416.67,0.00), (311.54,315.38), (100.00,262.50)]
[(416.67,0.00), (620.00,0.00), (620.00,286.36), (350.84,343.46), (311.54,315.38)]
[(620.00,286.36), (620.00,600.00), (366.88,600.00), (350.84,343.46)]
(480,400) -> (520,480)
(150,150) -> (300,100)
```

Las dos últimas líneas aparecen solo cuando se proporciona `examples/contrataciones1.txt`. La caja de este ejemplo va de `(100,0)` a `(620,600)`. Cada polígono tiene el índice de su central de entrada. Se admite una rotación cíclica del vértice inicial siempre que los puntos y el sentido antihorario coincidan.

- Parte 1: `A-B` (16) + `B-C` (18) + `C-D` (7) = 41 km.
- Parte 2: `A B C D A` = 16 + 18 + 7 + 32 = 73 km. Las otras dos rutas posibles cuestan 89 (`A B D C A`) y 116 (`A C B D A`).
- Parte 3: lo que sale de `A` es 48 + 12 + 18 = 78, y sí se puede mandar todo hasta `D`.

### Salida esperada de `examples/entrada2.txt` (Partes 1 a 3, calculada a mano)

Cinco colonias; las distancias `0` (por ejemplo `A-C` o `B-D`) significan que no se puede cablear entre ellas.

```text
(A,B)
(B,C)
(C,E)
(D,E)
A B C D E A
13
```

- Desde `A`: `B` cuesta 4 y `E` 9; entra `B`.
- Desde `{A, B}`: `C` cuesta 3 (vía `B`); entra `C`.
- Desde `{A, B, C}`: `E` baja a 2 (vía `C`) y `D` cuesta 6; entra `E`.
- Desde `{A, B, C, E}`: `D` baja a 5 (vía `E`); entra `D`. Total: 4 + 3 + 2 + 5 = 14 km.
- Parte 2: `A` y `B` solo tienen dos vecinos cada uno, así que la ruta tiene que usar `E-A`, `A-B` y `B-C`, y de `C` solo queda pasar por `D` para llegar a `E`. El único ciclo es `A B C D E A` = 4 + 3 + 6 + 5 + 9 = 27 km (su reverso `A E D C B A` cuesta lo mismo, pero se encuentra después).
- Parte 3: por `A -> E` pasan 8; por `A -> B -> C` pasan 5 (`B -> C` solo deja 5), de los cuales 4 van directo a `E` y 1 por `C -> D -> E`. Total: 13, que es lo mismo que el corte `{A, B}`: 8 (`A -> E`) + 5 (`B -> C`).

### Salida esperada de `examples/entrada3.txt` (Partes 1 a 3, calculada a mano)

Caso sin ruta y sin flujo: `D` solo tiene camino con `A`, y en capacidades nadie le puede mandar datos a `D`.

```text
(A,B)
(B,C)
(A,D)
No existe ruta
0
```

- Parte 1: desde `A` entra `B` (3); `C` baja a 2 (vía `B`) y entra; `D` solo se conecta con `A` (4). Total: 3 + 2 + 4 = 9 km.
- Parte 2: `D` tiene un solo vecino, así que se puede llegar a `D` pero no salir hacia otra colonia: no hay ciclo que visite todas.
- Parte 3: la columna de `D` en capacidades es toda 0, así que ninguna colonia le puede mandar información y el flujo es 0.

## Supuestos
1. Una distancia `0` fuera de la diagonal significa que no se puede meter cable entre esas colonias.
2. Si el grafo de distancias no es conexo, la Parte 1 solo cablea las colonias alcanzables desde `A`.
3. La matriz de capacidades es **dirigida**: `capacidad[i][j]` puede ser distinta de `capacidad[j][i]`.
4. Nodo inicial (fuente) = `A` (índice 0); nodo final (destino) = la última colonia (índice `N-1`).
5. Internamente todo es 0-indexed; se convierte a letras solo al imprimir.
6. Con una sola colonia (`N = 1`) no hay ruta del repartidor, porque no existe la arista de `A` a `A` (la diagonal es 0); se imprime `No existe ruta`. El flujo es 0 porque la fuente y el destino son la misma colonia.
7. `N >= 1`. Las distancias y capacidades son enteras no negativas. La cantidad `n` de centrales es independiente de `N`: puede haber colonias sin central y colonias con varias.
8. Una lista vacía de centrales no imprime polígonos. Consultar una contratación exige al menos una central. Una sola central tiene como región toda la caja ampliada 100 unidades por lado.
9. En una frontera de Voronoi o fuera de la caja se comparan distancias al cuadrado para confirmar la central más cercana. En empate gana el índice menor de entrada. Centrales repetidas comparten región y se prefiere la primera.
10. Los cálculos de vértices usan punto flotante. Para pertenencia se tolera un error de `1e-9` escalado por el tamaño de cada arista. Los puntos próximos a una frontera dentro de esa tolerancia se resuelven por distancias sin tolerancia. Redondear a dos decimales afecta solo la impresión, no las consultas.

## Restricciones
- Solo algoritmos vistos en clase: Prim (técnica avara) para la Parte 1, ramificación y poda para la Parte 2, Ford-Fulkerson para la Parte 3, vueltas izquierda/derecha y diagramas de Voronoi para la Parte 4.
- Sin librerías externas, solo biblioteca estándar.

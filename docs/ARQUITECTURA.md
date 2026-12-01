# Arquitectura

## Estructura

```
.
├── README.md
├── docs/
│   ├── ESPECIFICACION.md
│   ├── ARQUITECTURA.md
│   ├── ALGORITMOS.md     # cada quien escribe la sección de su parte
│   ├── REPARTO.md
│   └── REFLEXION.md      # una sección por persona
├── examples/             # entrada1.txt (ejemplo del enunciado) + entradas extra
└── src/
    ├── main.py           # orquesta e imprime; sin lógica de algoritmos
    ├── io_utils.py       # lectura de la entrada y nombres con letras
    ├── cableado.py       # Parte 1: Prim
    ├── ruta.py           # Parte 2: ramificación y poda
    ├── flujo.py          # Parte 3: Ford-Fulkerson
    └── centrales.py      # Parte 4: Voronoi con vueltas izquierda/derecha
```

## Contratos (firmas acordadas)

| Módulo | Función | Contrato |
|---|---|---|
| `io_utils` | `leer_entrada(path: str) -> tuple[int, list[list[int]], list[list[int]], list[tuple[int, int]]]` | Devuelve `(n, distancias, capacidades, centrales)`. |
| `io_utils` | `letra(i: int) -> str` | `0 -> "A"`, `1 -> "B"`, ... |
| `cableado` | `cableado_optimo(distancias: list[list[int]]) -> list[tuple[int, int]]` | Arcos del árbol en el orden en que Prim los agrega desde el nodo 0; cada par con el índice menor primero. |
| `ruta` | `ruta_mas_corta(distancias: list[list[int]]) -> list[int] \| None` | Ciclo que empieza y termina en 0 (ej. `[0, 1, 2, 3, 0]`), o `None` si no existe. |
| `flujo` | `flujo_maximo(capacidades: list[list[int]], fuente: int, destino: int) -> int` | Valor del flujo máximo. No modifica la matriz recibida. |
| `io_utils` | `leer_contrataciones(path: str) -> list[tuple[int, int]]` | Pares `(x,y)` de nuevas contrataciones. |
| `centrales` | `orientacion(p, q, r) -> float` | Producto cruz: > 0 izquierda, < 0 derecha, 0 colineales. |
| `centrales` | `poligonos_voronoi(centrales) -> list[list[tuple[float, float]]]` | Un polígono por central, antihorario, recortado con la caja. |
| `centrales` | `central_mas_cercana(centrales, poligonos, punto) -> int` | Índice de la central más cercana; en empate, el menor. |

## Reglas
- Los módulos de algoritmos no leen archivos ni imprimen; solo `main.py` imprime.
- Cada función lleva arriba un comentario `#funcion nombre: complejidad O(...), porque ...`, como en las actividades anteriores.
- Python 3.10 o superior por las anotaciones `| None`.
- Sin dependencias externas.
- Si cambia una firma, se actualiza este archivo en el mismo PR.

## Parte 4: geometría y consultas

`centrales.py` recibe las coordenadas que ya devuelve `leer_entrada`. La cantidad `n` de centrales no depende de `N`, el número de colonias de las matrices. `orientacion` calcula el producto cruz y no modifica los puntos.

`poligonos_voronoi` inicia cada región con la caja `(min_x - 100, min_y - 100)` a `(max_x + 100, max_y + 100)` en sentido antihorario. Para cada par de centrales distintas usa su mediatriz dirigida de modo que la central de la región quede a la izquierda. Conserva los vértices de ese lado e inserta las intersecciones con las aristas. No repite el primer vértice al final. Una lista de centrales vacía devuelve `[]`; una central devuelve toda la caja. Las centrales con coordenadas repetidas reciben la misma región.

`central_mas_cercana` prueba las aristas de cada polígono convexo antihorario. Usa una tolerancia de `1e-9` multiplicada por la escala de la arista para absorber el redondeo de los vértices. Si el punto queda en una frontera dentro de esa tolerancia, confirma la central comparando distancias al cuadrado, sin tolerancia. Usa el mismo respaldo fuera de la caja. Solo actualiza con una distancia estrictamente menor, por lo que los empates favorecen al índice menor. Rechaza consultas sin centrales o con distinta cantidad de polígonos y centrales mediante `ValueError`.

`leer_contrataciones` lee pares enteros, ignora líneas en blanco y tolera espacios. Un archivo vacío devuelve `[]`. `main.py` admite un archivo de entrada y un segundo archivo opcional, calcula los polígonos una sola vez y reutiliza ese resultado en las consultas. Solo `main.py` imprime, con dos decimales en los vértices y coordenadas enteras en las contrataciones.

## Verificación y entrega

`tests/test_centrales.py` valida la geometría y contrasta consultas con distancias independientes. `tests/test_main.py` comprueba el programa por `subprocess` y conserva las salidas anteriores. Las pruebas usan solamente `unittest` y biblioteca estándar.

`docs/entregable/` contiene el PDF y el ZIP. El proyecto dentro del ZIP incluye `src/`, `examples/`, `tests/`, `docs/` y `README.md`, pero excluye `.git`, cachés y los PDF/ZIP de `docs/entregable/`. Conserva la nota `docs/entregable/README.md`.

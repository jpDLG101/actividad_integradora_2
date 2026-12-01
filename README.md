# Actividad Integradora 2 — Servicios de Internet

Programa en Python que ayuda a una empresa que quiere ofrecer servicios de Internet en una ciudad. Usa solo la biblioteca estándar.

| Parte | Resultado | Algoritmo |
|---|---|---|
| 1 | Forma óptima de cablear las colonias con fibra óptica | Prim (avaro) |
| 2 | Ruta más corta del repartidor que visita cada colonia y regresa al origen | Ramificación y poda |
| 3 | Flujo máximo de información del nodo inicial al final | Ford-Fulkerson |
| 4 | Central más cercana a una nueva contratación (polígonos) | Vueltas izquierda/derecha + diagramas de Voronoi |

## Requisitos y ejecución

Python **3.10 o superior**. No se instala ningún paquete: el programa usa únicamente la biblioteca estándar. Ejecuta los comandos desde la raíz del proyecto.

```bash
python3 src/main.py examples/entrada1.txt
# opcional: consultar la central más cercana a nuevas contrataciones
python3 src/main.py examples/entrada1.txt examples/contrataciones1.txt
```

El primer archivo contiene el número de colonias, las dos matrices y las coordenadas de las centrales. El segundo es opcional y contiene un par `(x,y)` por línea. La cantidad de centrales es independiente del número de colonias.

## Salida esperada

Con los dos archivos del ejemplo anterior:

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

Sin el segundo archivo se omiten las dos últimas líneas. Cada polígono corresponde a la central en la misma posición de la entrada. Sus vértices van en sentido antihorario y se recortan a la caja de las centrales ampliada 100 unidades por lado. El vértice inicial puede variar sin cambiar la región.

En empates gana la central con menor índice de entrada. Para puntos fuera de la caja o sobre una frontera numéricamente ambigua, la consulta compara distancias al cuadrado. Las centrales repetidas comparten región y gana la primera.

## Complejidades

`N` es la cantidad de colonias, `n` la cantidad de centrales, `F` el flujo máximo entero y `C` el número de contrataciones. El espacio auxiliar excluye la entrada y el resultado que se devuelve.

| Parte | Tiempo | Espacio auxiliar |
|---|---|---|
| Prim con matriz | O(N²) | O(N) |
| Ruta con ramificación y poda | O(N!), peor caso | O(N) |
| Ford-Fulkerson con DFS y matriz | O(N² · F), más O(N²) de copia inicial | O(N²) |
| Construcción de Voronoi por recortes | O(n³) | O(n), más hasta O(n²) para los polígonos devueltos |
| Una consulta de central | O(n²), respaldo O(n) | O(1) |

El tiempo total es O(N! + N² · (F + 1) + n³ + C · n²). No se supone que el número de centrales sea igual al de colonias ni que `F` sea pequeño. La memoria total incluye las matrices O(N²), los polígonos hasta O(n²) y las contrataciones O(C).

## Pruebas

```bash
python3 -m unittest discover -s tests -v
```

Las 13 pruebas cubren la salida completa del ejemplo, regresiones de las Partes 1 a 3 en las tres entradas del equipo, orientación, caja, áreas, fronteras, empates, puntos exteriores, centrales colineales y repetidas, una central, listas vacías y lectura de contrataciones. Incluyen 100 diagramas con semilla fija cuyas consultas se comparan con una búsqueda independiente por distancia.

## Documentación

- [ESPECIFICACION](docs/ESPECIFICACION.md): entrada, salida y supuestos.
- [ARQUITECTURA](docs/ARQUITECTURA.md): módulos y contratos.
- [ALGORITMOS](docs/ALGORITMOS.md): funcionamiento, ejemplos y complejidades de las cuatro partes.
- [REFLEXION](docs/REFLEXION.md): reflexiones individuales de los tres integrantes.
- [REPARTO](docs/REPARTO.md): quién hace qué y en qué orden.

## Entregable

En el repositorio, el PDF de explicación y el ZIP se guardan en `docs/entregable/`. El ZIP contiene la carpeta `A01563998_ActInt2/`, con el PDF y el proyecto en `actividad_integradora_2/`. Al descomprimir, el PDF está junto a la carpeta del proyecto. Se excluyen `.git`, cachés y los PDF/ZIP de `docs/entregable/` para evitar copias recursivas. Consulta el estado de la portada en [la nota del entregable](docs/entregable/README.md).

## Trabajo del equipo

El trabajo se hace en orden, un issue por persona: [#1](../../issues/1) → [#2](../../issues/2) → [#3](../../issues/3). Ver [REPARTO](docs/REPARTO.md).

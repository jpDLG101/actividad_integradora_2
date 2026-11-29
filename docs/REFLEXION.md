# Reflexión

## Juan Pablo De León Gómez — A01563998

Me tocó la Parte 1, el cableado con fibra óptica, y la base del proyecto: leer la entrada, nombrar las colonias con letras y armar el `main.py` sobre el que trabajan Ricky y Fabian.

El problema se resuelve con un árbol de expansión mínima y lo hice con Prim, que es un algoritmo avaro. Lo que más me sirvió fue compararlo con la actividad del cambio de monedas. Ahí el método avaro fallaba en algunos casos: con monedas de 4, 3 y 1 y un cambio de 6, tomaba primero la de 4 y terminaba usando tres monedas en vez de dos. Por eso al principio desconfiaba de que escoger siempre la arista más barata diera el cableado óptimo. La diferencia es que en Prim la arista más barata que conecta una colonia ya cableada con una que no lo está siempre forma parte de algún árbol mínimo, así que esa decisión nunca hay que deshacerla. En las monedas no existe esa garantía, y entendí que no basta con que un algoritmo sea avaro; hay que saber si el problema permite que la decisión local sea la correcta.

Como la entrada es una matriz de adyacencias, implementé Prim en O(N²): en cada paso recorro una fila para escoger la colonia más barata y otra para actualizar los costos. Usar una fila de prioridad no ayuda aquí, porque de todos modos hay que leer las N² celdas de la matriz. También tuve que decidir qué significa una distancia 0 fuera de la diagonal. La tomé como que no se puede meter cable entre esas colonias, y si el grafo no es conexo, el programa solo cablea las colonias a las que se puede llegar desde A. Para estar seguro de que funcionaba, calculé a mano el ejemplo del enunciado y un caso de 5 colonias con aristas faltantes, y comparé contra la salida del programa.

En cuanto al trabajo en equipo, esta vez lo repartimos en orden: cada quien empieza cuando el anterior ya terminó. Eso me obligó a dejar las firmas de las funciones bien definidas en `ARQUITECTURA.md` y la lectura de la entrada completa, incluyendo las centrales que yo no uso, para que Ricky y Fabian no tuvieran que cambiar mi parte. Me quedo con que, en un proyecto así, lo primero que se programa tiene que pensar en quien viene después.

## Ricardo Becerra Bitar — A01564070

_Pendiente._

## Fabian Zahir Fuentes González — A01569349

_Pendiente._

# Reflexión

## Juan Pablo De León Gómez — A01563998

Me tocó hacer la Parte 1, que es el cableado con fibra óptica, y también la base del proyecto, o sea leer la entrada, cambiar los números de las colonias por letras y armar el `main.py` sobre el que van a trabajar Ricky y Fabian.

Para resolver el cableado se necesita un árbol de expansión mínima y lo hice con Prim, que es un algoritmo avaro. Al inicio no me convencía mucho, porque en la actividad del cambio de monedas el método avaro fallaba en algunos casos. Por ejemplo, con monedas de 4, 3 y 1 y un cambio de 6, tomaba primero la de 4 y terminaba usando tres monedas en lugar de dos. En Prim esto no pasa, porque la arista más barata que conecta una colonia que ya tiene cable con una que todavía no tiene siempre forma parte de algún árbol mínimo, por lo que nunca hay que regresarse a cambiar esa decisión. Con esto me quedó claro que antes de usar un algoritmo avaro hay que revisar si el problema permite que la mejor decisión en cada paso sea también la mejor al final.

Como la entrada viene en una matriz de adyacencias, Prim queda en O(N²): en cada paso recorro una fila para escoger la colonia más barata y otra para actualizar los costos. Usar una fila de prioridad no ayuda mucho aquí, porque de todos modos hay que leer las N² celdas de la matriz. También tuve que decidir qué hacer con las distancias en 0 fuera de la diagonal. Las tomé como que no se puede meter cable entre esas colonias, y si el grafo no es conexo el programa solo cablea las colonias a las que se puede llegar desde A. Para asegurarme de que funcionaba, calculé a mano el ejemplo del enunciado y un caso de 5 colonias con aristas faltantes, y los comparé con lo que imprime el programa.

Esta vez el trabajo en equipo lo repartimos en orden, cada quien empieza cuando el anterior ya terminó. Por lo mismo tuve que dejar bien definidas las firmas de las funciones en `ARQUITECTURA.md` y la lectura de la entrada completa, incluyendo las centrales aunque yo no las uso, para que Ricky y Fabian no tengan que cambiar mi parte. Si yo dejaba algo a medias, el que seguía tenía que arreglarlo antes de empezar lo suyo.

## Ricardo Becerra Bitar — A01564070

_Pendiente._

## Fabian Zahir Fuentes González — A01569349

_Pendiente._

# Actividad Integradora 2 — Servicios de Internet

Programa en Python que ayuda a una empresa que quiere ofrecer servicios de Internet en una ciudad. Usa solo la biblioteca estándar.

| Parte | Resultado | Algoritmo |
|---|---|---|
| 1 | Forma óptima de cablear las colonias con fibra óptica | Prim (avaro) |
| 2 | Ruta más corta del repartidor que visita cada colonia y regresa al origen | Ramificación y poda |
| 3 | Flujo máximo de información del nodo inicial al final | Ford-Fulkerson |
| 4 | Central más cercana a una nueva contratación (polígonos) | Vueltas izquierda/derecha + diagramas de Voronoi |

## Ejecución

```bash
python3 src/main.py examples/entrada1.txt
# opcional: consultar la central más cercana a nuevas contrataciones
python3 src/main.py examples/entrada1.txt examples/contrataciones1.txt
```

## Documentación

- [ESPECIFICACION](docs/ESPECIFICACION.md): entrada, salida y supuestos.
- [ARQUITECTURA](docs/ARQUITECTURA.md): módulos y contratos.
- [REPARTO](docs/REPARTO.md): quién hace qué y en qué orden.

## Trabajo del equipo

El trabajo se hace en orden, un issue por persona: [#1](../../issues/1) → [#2](../../issues/2) → [#3](../../issues/3). Ver [REPARTO](docs/REPARTO.md).

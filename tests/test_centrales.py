import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from centrales import central_mas_cercana, orientacion, poligonos_voronoi


class TestCentrales(unittest.TestCase):
    #funcion test_orientacion: complejidad O(1), porque verifica tres casos fijos
    def test_orientacion(self):
        self.assertEqual(orientacion((0, 0), (2, 0), (1, 3)), 6)
        self.assertEqual(orientacion((0, 0), (2, 0), (1, -3)), -6)
        self.assertEqual(orientacion((0, 0), (2, 0), (5, 0)), 0)

    #funcion test_poligonos_enunciado: complejidad O(1), porque usa cuatro centrales fijas
    def test_poligonos_enunciado(self):
        centrales = [(200, 500), (300, 100), (450, 150), (520, 480)]
        esperados = [
            [(366.88, 600), (100, 600), (100, 262.50), (311.54, 315.38), (350.84, 343.46)],
            [(100, 0), (416.67, 0), (311.54, 315.38), (100, 262.50)],
            [(416.67, 0), (620, 0), (620, 286.36), (350.84, 343.46), (311.54, 315.38)],
            [(620, 286.36), (620, 600), (366.88, 600), (350.84, 343.46)],
        ]
        actuales = poligonos_voronoi(centrales)
        self.assertEqual(len(actuales), 4)
        for actual, esperado in zip(actuales, esperados):
            redondeado = [(round(x, 2), round(y, 2)) for x, y in actual]
            rotaciones = [esperado[i:] + esperado[:i] for i in range(len(esperado))]
            self.assertIn(redondeado, rotaciones)
        self.assertEqual(central_mas_cercana(centrales, actuales, (480, 400)), 3)
        self.assertEqual(central_mas_cercana(centrales, actuales, (150, 150)), 1)

    #funcion test_una_central: complejidad O(1), porque usa una central
    def test_una_central(self):
        centrales = [(-10, -20)]
        poligonos = poligonos_voronoi(centrales)
        self.assertEqual(poligonos, [[(-110., -120.), (90., -120.), (90., 80.), (-110., 80.)]])
        self.assertEqual(central_mas_cercana(centrales, poligonos, (9999, -9999)), 0)

    #funcion test_vacio: complejidad O(1), porque no hay centrales
    def test_vacio(self):
        self.assertEqual(poligonos_voronoi([]), [])
        with self.assertRaises(ValueError):
            central_mas_cercana([], [], (0, 0))

    #funcion test_empates_y_fuera_de_caja: complejidad O(1), porque usa dos centrales y puntos fijos
    def test_empates_y_fuera_de_caja(self):
        centrales = [(10, 0), (-10, 0)]
        poligonos = poligonos_voronoi(centrales)
        for punto in [(0, 0), (0, 100), (0, 10000)]:
            self.assertEqual(central_mas_cercana(centrales, poligonos, punto), 0)
        self.assertEqual(central_mas_cercana(centrales, poligonos, (-10000, 0)), 1)
        # Un punto muy cercano a la frontera sigue perteneciendo al lado correcto.
        self.assertEqual(central_mas_cercana(centrales, poligonos, (-1e-10, 0)), 1)

    #funcion test_colineales_y_repetidas: complejidad O(1), porque usa casos de hasta cuatro centrales
    def test_colineales_y_repetidas(self):
        casos = [([(0, 0), (0, 10), (0, 20)], (0, 15), 1),
                 ([(0, 0), (10, 0), (20, 0)], (15, 0), 1),
                 ([(0, 0), (0, 0), (10, 0)], (0, 0), 0),
                 ([(0, 0)] * 3, (0, 500), 0),
                 ([(0, 0), (10, 0), (10, 10), (0, 10)], (5, 5), 0)]
        for centrales, punto, esperado in casos:
            with self.subTest(centrales=centrales):
                poligonos = poligonos_voronoi(centrales)
                self.assertEqual(len(poligonos), len(centrales))
                self.assertEqual(central_mas_cercana(centrales, poligonos, punto), esperado)

    #funcion test_contrato_y_no_mutacion: complejidad O(1), porque usa dos centrales
    def test_contrato_y_no_mutacion(self):
        centrales = [(0, 0), (10, 10)]
        copia = centrales[:]
        poligonos = poligonos_voronoi(centrales)
        copia_poligonos = [p[:] for p in poligonos]
        central_mas_cercana(centrales, poligonos, (4, 5))
        self.assertEqual(centrales, copia)
        self.assertEqual(poligonos, copia_poligonos)
        with self.assertRaises(ValueError):
            central_mas_cercana(centrales, [], (4, 5))

    #funcion test_consultas_contra_distancias: complejidad O(D * (n^3 + C * n^2)), para D diagramas y C consultas por diagrama
    def test_consultas_contra_distancias(self):
        rng = random.Random(20261130)
        for _ in range(100):
            centrales = [(rng.randint(-1000, 1000), rng.randint(-1000, 1000))
                         for _ in range(rng.randint(1, 15))]
            poligonos = poligonos_voronoi(centrales)
            puntos = centrales + [(rng.randint(-2000, 2000), rng.randint(-2000, 2000))
                                   for _ in range(30)]
            for punto in puntos:
                # Oraculo independiente: busqueda directa por distancia euclidiana al cuadrado.
                esperado = min(range(len(centrales)), key=lambda i:
                               (punto[0] - centrales[i][0]) ** 2 + (punto[1] - centrales[i][1]) ** 2)
                self.assertEqual(central_mas_cercana(centrales, poligonos, punto), esperado)

    #funcion test_geometria_y_area: complejidad O(n^3), porque revisa cada vertice contra todas las centrales
    def test_geometria_y_area(self):
        centrales = [(-30, 50), (0, -70), (80, 90), (13, 14), (120, 40)]
        poligonos = poligonos_voronoi(centrales)
        area_total = 0
        for i, poligono in enumerate(poligonos):
            area_doble = 0
            for k, a in enumerate(poligono):
                b = poligono[(k + 1) % len(poligono)]
                c = poligono[(k + 2) % len(poligono)]
                self.assertGreaterEqual(orientacion(a, b, c), -1e-7)
                area_doble += a[0] * b[1] - a[1] * b[0]
                distancia_i = (a[0] - centrales[i][0]) ** 2 + (a[1] - centrales[i][1]) ** 2
                for xj, yj in centrales:
                    self.assertLessEqual(distancia_i, (a[0] - xj) ** 2 + (a[1] - yj) ** 2 + 1e-7)
            self.assertGreater(area_doble, 0)  # sentido antihorario
            area_total += area_doble / 2
        self.assertAlmostEqual(area_total, 350 * 360)

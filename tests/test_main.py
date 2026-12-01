import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))
from io_utils import leer_contrataciones


class TestIntegracion(unittest.TestCase):
    #funcion test_salida_completa: complejidad O(1), porque ejecuta la entrada fija de cuatro colonias
    def test_salida_completa(self):
        resultado = subprocess.run([sys.executable, "src/main.py", "examples/entrada1.txt",
                                    "examples/contrataciones1.txt"], cwd=RAIZ,
                                   capture_output=True, text=True, check=True)
        self.assertEqual(resultado.stderr, "")
        self.assertEqual(resultado.stdout, """(A,B)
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
""")

    #funcion test_regresion_partes_1_a_3: complejidad O(1), porque usa los tres ejemplos fijos del equipo
    def test_regresion_partes_1_a_3(self):
        esperados = ["(A,B)\n(B,C)\n(C,D)\nA B C D A\n78",
                     "(A,B)\n(B,C)\n(C,E)\n(D,E)\nA B C D E A\n13",
                     "(A,B)\n(B,C)\n(A,D)\nNo existe ruta\n0"]
        for i, esperado in enumerate(esperados, 1):
            with self.subTest(entrada=i):
                resultado = subprocess.run([sys.executable, "src/main.py", f"examples/entrada{i}.txt"],
                                           cwd=RAIZ, capture_output=True, text=True, check=True)
                lineas = resultado.stdout.splitlines()
                previas = esperado.splitlines()
                self.assertEqual(lineas[:len(previas)], previas)
                self.assertEqual(len(lineas), len(previas) + [4, 5, 4][i - 1])
                self.assertNotIn("->", resultado.stdout)

    #funcion test_leer_contrataciones: complejidad O(C), porque lee C pares de un archivo temporal
    def test_leer_contrataciones(self):
        with tempfile.TemporaryDirectory() as carpeta:
            archivo = Path(carpeta) / "puntos.txt"
            archivo.write_text("\n  ( -5, 10 ) \n\n (480,400)\n", encoding="utf-8")
            self.assertEqual(leer_contrataciones(str(archivo)), [(-5, 10), (480, 400)])
            archivo.write_text("\n", encoding="utf-8")
            self.assertEqual(leer_contrataciones(str(archivo)), [])

    #funcion test_uso: complejidad O(1), porque solo comprueba los argumentos
    def test_uso(self):
        resultado = subprocess.run([sys.executable, "src/main.py"], cwd=RAIZ,
                                   capture_output=True, text=True)
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("Uso:", resultado.stdout)

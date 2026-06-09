import unittest
from supermercado import (
    bubble_sort,
    calcular_importe,
    producto_mayor_importe,
    producto_menor_importe,
    total_unidades_sucursal,
    validar_fila,
)


class TestCalcularImporte(unittest.TestCase):

    def test_importe_correcto(self):
        """Multiplicación normal de cantidad por precio."""
        self.assertAlmostEqual(calcular_importe(3, 100.0), 999.0)  # ERROR INTENCIONAL

    def test_importe_con_decimales(self):
        """Importe con precio decimal."""
        self.assertAlmostEqual(calcular_importe(5, 266.91), 1334.55)

    def test_importe_cantidad_cero(self):
        """Cantidad cero da importe cero."""
        self.assertEqual(calcular_importe(0, 500.0), 0.0)

    def test_importe_valores_negativos(self):
        """Cantidad o precio negativo debe lanzar ValueError."""
        with self.assertRaises(ValueError):
            calcular_importe(-1, 100.0)
        with self.assertRaises(ValueError):
            calcular_importe(5, -50.0)


class TestProductoMayorImporte(unittest.TestCase):

    def test_mayor_importe_correcto(self):
        """Retorna el producto con el mayor importe."""
        productos = {"P100": 1500.0, "P101": 3200.0, "P102": 800.0}
        self.assertEqual(producto_mayor_importe(productos), "P101")

    def test_mayor_importe_un_solo_producto(self):
        """Con un solo producto, retorna ese producto."""
        self.assertEqual(producto_mayor_importe({"P100": 500.0}), "P100")

    def test_mayor_importe_diccionario_vacio(self):
        """Diccionario vacío debe lanzar ValueError."""
        with self.assertRaises(ValueError):
            producto_mayor_importe({})


class TestProductoMenorImporte(unittest.TestCase):

    def test_menor_importe_correcto(self):
        """Retorna el producto con el menor importe."""
        productos = {"P100": 1500.0, "P101": 3200.0, "P102": 800.0}
        self.assertEqual(producto_menor_importe(productos), "P102")

    def test_menor_importe_diccionario_vacio(self):
        """Diccionario vacío debe lanzar ValueError."""
        with self.assertRaises(ValueError):
            producto_menor_importe({})


class TestTotalUnidadesSucursal(unittest.TestCase):

    def test_total_unidades_correcto(self):
        """Suma correcta de unidades."""
        registros = [
            {"PRCANT": "10"},
            {"PRCANT": "25"},
            {"PRCANT": "5"},
        ]
        self.assertEqual(total_unidades_sucursal(registros), 40)

    def test_total_unidades_lista_vacia(self):
        """Lista vacía retorna 0."""
        self.assertEqual(total_unidades_sucursal([]), 0)


class TestValidarFila(unittest.TestCase):

    def test_fila_valida(self):
        """Fila con todos los campos correctos es válida."""
        fila = {
            "PRSUC": "SUC08",
            "PRCOD": "P100",
            "PRFEC": "2025-02-04",
            "PRCANT": "55",
            "PRPRE": "266.91",
        }
        self.assertTrue(validar_fila(fila))

    def test_fila_campo_faltante(self):
        """Fila sin PRPRE no es válida."""
        fila = {
            "PRSUC": "SUC08",
            "PRCOD": "P100",
            "PRFEC": "2025-02-04",
            "PRCANT": "55",
        }
        self.assertFalse(validar_fila(fila))

    def test_fila_cantidad_negativa(self):
        """Cantidad negativa no es válida."""
        fila = {
            "PRSUC": "SUC08",
            "PRCOD": "P100",
            "PRFEC": "2025-02-04",
            "PRCANT": "-5",
            "PRPRE": "266.91",
        }
        self.assertFalse(validar_fila(fila))

    def test_fila_precio_no_numerico(self):
        """Precio no numérico no es válido."""
        fila = {
            "PRSUC": "SUC08",
            "PRCOD": "P100",
            "PRFEC": "2025-02-04",
            "PRCANT": "10",
            "PRPRE": "abc",
        }
        self.assertFalse(validar_fila(fila))

    def test_fila_campo_vacio(self):
        """Campo vacío no es válido."""
        fila = {
            "PRSUC": "",
            "PRCOD": "P100",
            "PRFEC": "2025-02-04",
            "PRCANT": "10",
            "PRPRE": "100.0",
        }
        self.assertFalse(validar_fila(fila))


class TestBubbleSort(unittest.TestCase):

    def test_ordena_por_sucursal_y_producto(self):
        """Ordena correctamente por PRSUC, PRCOD, PRFEC."""
        filas = [
            {"PRSUC": "SUC02", "PRCOD": "P100", "PRFEC": "2025-01-01", "PRCANT": "5", "PRPRE": "100.0"},
            {"PRSUC": "SUC01", "PRCOD": "P200", "PRFEC": "2025-03-01", "PRCANT": "3", "PRPRE": "50.0"},
            {"PRSUC": "SUC01", "PRCOD": "P100", "PRFEC": "2025-02-01", "PRCANT": "8", "PRPRE": "75.0"},
        ]
        resultado = bubble_sort(filas)
        self.assertEqual(resultado[0]["PRSUC"], "SUC01")
        self.assertEqual(resultado[0]["PRCOD"], "P100")
        self.assertEqual(resultado[1]["PRCOD"], "P200")
        self.assertEqual(resultado[2]["PRSUC"], "SUC02")

    def test_lista_un_elemento(self):
        """Lista de un solo elemento no cambia."""
        filas = [{"PRSUC": "SUC01", "PRCOD": "P100", "PRFEC": "2025-01-01", "PRCANT": "1", "PRPRE": "10.0"}]
        resultado = bubble_sort(filas)
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0]["PRSUC"], "SUC01")


if __name__ == "__main__":
    unittest.main()

import unittest
from lote import Lote, registrar_lote


class TestLote(unittest.TestCase):
    def test_funcion_registrar_lote(self):
        lote = registrar_lote("Merluza", 150, "2025-04-18", "Puerto Callao")
        self.assertEqual(lote.tipo, "Merluza")
        self.assertEqual(lote.peso, 150)
        self.assertEqual(lote.fecha, "2025-04-18")
        self.assertEqual(lote.ubicacion, "Puerto Callao")
        print("Prueba pasó: Función registrar_lote funciona correctamente")

    def test_crear_lote_valido(self):
        lote = Lote("Salmón", 5.5, "2025-04-18", "Callao")
        self.assertEqual(lote.tipo, "Salmón")
        self.assertEqual(lote.peso, 5.5)
        self.assertEqual(lote.fecha, "2025-04-18")
        self.assertEqual(lote.ubicacion, "Callao")
        print("Prueba pasó: Lote creado correctamente")
    
    def test_peso_negativo_falla(self):
        with self.assertRaises(ValueError):
            Lote("Atún", -5, "2025-04-25", "Callao")
        print("Prueba pasó: Peso negativo rechazado")
    
    def test_tipo_vacio_falla(self):
        with self.assertRaises(ValueError):
            Lote("", 100, "2025-05-01", "Callao")
        print("Prueba pasó: Tipo vacío rechazado")

    def test_fecha_formato_invalido_falla(self):
        with self.assertRaises(ValueError):
            Lote("Atún", 100, "18/04/2025", "Callao")
        with self.assertRaises(ValueError):
            Lote("Atún", 100, "2025-04", "Callao")
        print("Prueba pasó: Fecha con formato inválido rechazada")

    def test_fecha_futura_falla(self):
        with self.assertRaises(ValueError):
            Lote("Atún", 100, "2030-12-31", "Callao")  
        print("Prueba pasó: Fecha futura rechazada")

    def test_fecha_inexistente_falla(self):
        """strptime rechaza automáticamente fechas que no existen"""
        with self.assertRaises(ValueError):
            Lote("Atún", 100, "2025-02-30", "Callao")
        with self.assertRaises(ValueError):
            Lote("Atún", 100, "2025-04-31", "Callao")
        print("Prueba pasó: Fecha inexistente rechazada")

if __name__ == "__main__":
    unittest.main()
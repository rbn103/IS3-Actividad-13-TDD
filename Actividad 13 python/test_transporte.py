import unittest
from lote import Lote
from transporte import Camion


class TestTransporte(unittest.TestCase):
    def test_asignar_camion_a_lote(self):
        camion = Camion("C-101", capacidad_kg=500)
        lote = Lote("Atún", peso=200, fecha="2025-06-01", ubicacion="Callao")
        
        camion.asignar_lote(lote)
        
        self.assertIn(lote, camion.lotes_asignados)
        self.assertEqual(camion.cantidad_lotes(), 1)
        print("Prueba pasó: Lote asignado correctamente al camión")
    
    def test_asignar_mismo_lote_dos_veces_falla(self):
        camion = Camion("C-101", 500)
        lote = Lote("Atún", 200, "2025-06-01", "Callao")
        camion.asignar_lote(lote)
        with self.assertRaises(ValueError):
            camion.asignar_lote(lote)
        print("Prueba pasó: Lote duplicado rechazado")
        
    def test_asignar_lote_excede_capacidad_falla(self):
        camion = Camion("C-101", capacidad_kg=500)
        lote = Lote("Atún", peso=600, fecha="2025-06-01", ubicacion="Callao")
        
        with self.assertRaises(ValueError):
            camion.asignar_lote(lote)
        print("Prueba pasó: Lote con peso excesivo rechazado")
    
    def test_asignar_lote_camion_ocupado_falla(self):
        camion = Camion("C-101", capacidad_kg=500)
        lote1 = Lote("Atún", peso=200, fecha="2025-06-01", ubicacion="Callao")
        lote2 = Lote("Merluza", peso=150, fecha="2025-06-02", ubicacion="Callao")
        
        camion.asignar_lote(lote1)
        camion.asignar_lote(lote2)  
        
        self.assertEqual(camion.cantidad_lotes(), 2)
        self.assertEqual(camion.peso_total(), 350)
        print("Prueba pasó: Múltiples lotes asignados correctamente")
    
    # Verificar límite de capacidad con múltiples lotes
    def test_asignar_multiples_lotes_hasta_capacidad(self):
        camion = Camion("C-101", capacidad_kg=500)
        lote1 = Lote("Atún", peso=200, fecha="2025-06-01", ubicacion="Callao")
        lote2 = Lote("Merluza", peso=200, fecha="2025-06-02", ubicacion="Callao")
        lote3 = Lote("Salmón", peso=150, fecha="2025-06-03", ubicacion="Callao")
        
        camion.asignar_lote(lote1)
        camion.asignar_lote(lote2)
        
        with self.assertRaises(ValueError):
            camion.asignar_lote(lote3)
        
        self.assertEqual(camion.cantidad_lotes(), 2)
        self.assertEqual(camion.peso_total(), 400)
        print("Prueba pasó: Capacidad respetada con múltiples lotes")

if __name__ == "__main__":
    unittest.main()
from lote import Lote
import re


class Camion:
    def __init__(self, patente, capacidad_kg):
        if not patente or not isinstance(patente, str):
            raise ValueError("La patente es obligatoria")
        if not re.match(r'^[A-Za-z0-9\-]{5,8}$', patente):
            raise ValueError("La patente debe consistir de entre 5 y 8 caracteres alfanuméricos/guiones")
        
        if not isinstance(capacidad_kg, (int, float)) or capacidad_kg <= 0:
            raise ValueError("La capacidad debe ser un número positivo")
        
        self.patente = patente.upper()
        self.capacidad_kg = capacidad_kg
        self.lotes_asignados = [] 

    def asignar_lote(self, lote):
        """Asigna un lote al camión. Se permitirán múltiples lotes."""
        if not isinstance(lote, Lote):
            raise ValueError("Debe asignarse una instancia válida de Lote")
        if lote in self.lotes_asignados:
            raise ValueError("El lote ya está asignado a este camión")
        
        peso_actual = sum(l.peso for l in self.lotes_asignados)
        peso_nuevo_total = peso_actual + lote.peso
        
        if peso_nuevo_total > self.capacidad_kg:
            raise ValueError(f"El peso total ({peso_nuevo_total} kg) excede la capacidad del camión ({self.capacidad_kg} kg)")
        
        self.lotes_asignados.append(lote)
    
    def peso_total(self):
        """Retorna el peso total de todos los lotes asignados"""
        return sum(l.peso for l in self.lotes_asignados)
    
    def cantidad_lotes(self):
        """Retorna la cantidad de lotes asignados"""
        return len(self.lotes_asignados)
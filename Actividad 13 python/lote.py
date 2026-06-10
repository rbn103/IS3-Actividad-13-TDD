from datetime import datetime

class Lote:
    def __init__(self, tipo, peso, fecha, ubicacion):
        if not tipo or not isinstance(tipo, str):
            raise ValueError("El tipo de pescado es obligatorio y debe ser texto")
        
        if not isinstance(peso, (int, float)) or peso <= 0:
            raise ValueError("El peso debe ser un número positivo")
        
        if not fecha or not isinstance(fecha, str):
            raise ValueError("La fecha de captura es obligatoria") 
        try:
            fecha_obj = datetime.strptime(fecha, "%Y-%m-%d")
            if fecha_obj > datetime.now():
                raise ValueError("La fecha de captura no puede ser futura")
        except ValueError as e:
            if "does not match format" in str(e):
                raise ValueError("La fecha debe tener formato YYYY-MM-DD")
            raise e
        
        if not ubicacion or not isinstance(ubicacion, str):
            raise ValueError("La ubicación de descarga es obligatoria")
        
        self.tipo = tipo
        self.peso = peso
        self.fecha = fecha
        self.ubicacion = ubicacion


def registrar_lote(tipo, peso, fecha, ubicacion):
    return Lote(tipo, peso, fecha, ubicacion)
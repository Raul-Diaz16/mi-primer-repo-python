import json
from datetime import datetime
from pathlib import Path


class RegistroClima:
    def __init__(self, ciudad, temperatura, viento, fecha_hora=None):
        self.ciudad = ciudad
        self.temperatura = temperatura
        self.viento = viento
        self.fecha_hora = fecha_hora or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def a_diccionario(self):
        return {
            "ciudad": self.ciudad,
            "temperatura": self.temperatura,
            "viento": self.viento,
            "fecha_hora": self.fecha_hora,
        }


class AlmacenClima:
    def __init__(self, archivo_json="historial_clima.json"):
        self.ruta_archivo = Path(archivo_json)
        self.registros = self._cargar()

    def _cargar(self):
        if not self.ruta_archivo.exists():
            return []
        with self.ruta_archivo.open("r", encoding="utf-8") as archivo:
            return json.load(archivo)

    def guardar_registro(self, registro):
        self.registros.append(registro.a_diccionario())
        with self.ruta_archivo.open("w", encoding="utf-8") as archivo:
            json.dump(self.registros, archivo, indent=2, ensure_ascii=False)
class Tarea:
    def __init__(self, titulo, prioridad="Media"):
        self.titulo = titulo
        self.prioridad = prioridad
        self.completada = False
    def marcar_completada(self):
        self.completada = True
    def mostrar_estado(self):
        self.completada = True
    def mostrar_estado(self):
        estado = "Completada" if self.completada else "Pendiente"
        return f"[{estado}] {self.titulo} (Prioridad: {self.prioridad})"
if __name__ == "__main__":
    tarea_1 = Tarea("Configurar entorno virtual", "Alta")
    tarea_2 = Tarea("Practicar clases en Python")

    tarea_1.marcar_completada()
    print(tarea_1.mostrar_estado())
    print(tarea_2.mostrar_estado())

import json
from pathlib import Path


class Tarea:
    def __init__(self, titulo, prioridad="Media", completada=False):
        self.titulo = titulo
        self.prioridad = prioridad
        self.completada = completada

    def marcar_completada(self):
        self.completada = True

    def a_diccionario(self):
        return {
            "titulo": self.titulo,
            "prioridad": self.prioridad,
            "completada": self.completada,
        }

    @classmethod
    def desde_diccionario(cls, datos):
        return cls(
            titulo=datos["titulo"],
            prioridad=datos.get("prioridad", "Media"),
            completada=datos.get("completada", False),
        )

    def mostrar_estado(self):
        estado = "Completada" if self.completada else "Pendiente"
        return f"[{estado}] {self.titulo} (Prioridad: {self.prioridad})"


class GestorTareas:
    def __init__(self, archivo_json="tareas.json"):
        self.ruta_archivo = Path(archivo_json)
        self.tareas = []
        self.cargar()

    def agregar_tarea(self, titulo, prioridad="Media"):
        nueva_tarea = Tarea(titulo=titulo, prioridad=prioridad)
        self.tareas.append(nueva_tarea)
        self.guardar()
        return nueva_tarea

    def completar_tarea(self, indice):
        if 0 <= indice < len(self.tareas):
            self.tareas[indice].marcar_completada()
            self.guardar()

    def guardar(self):
        datos = [t.a_diccionario() for t in self.tareas]
        with self.ruta_archivo.open("w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=2, ensure_ascii=False)

    def cargar(self):
        if not self.ruta_archivo.exists():
            self.tareas = []
            return
        with self.ruta_archivo.open("r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
        self.tareas = [Tarea.desde_diccionario(item) for item in datos]

    def listar_tareas(self):
        for i, tarea in enumerate(self.tareas):
            print(f"{i}. {tarea.mostrar_estado()}")


if __name__ == "__main__":
    gestor = GestorTareas()

    if not gestor.tareas:
        gestor.agregar_tarea("Configurar entorno virtual", "Alta")
        gestor.agregar_tarea("Practicar clases en Python")
        gestor.completar_tarea(0)

    gestor.listar_tareas()
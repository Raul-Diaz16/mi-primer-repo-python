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

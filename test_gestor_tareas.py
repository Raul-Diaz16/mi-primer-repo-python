import tempfile
import unittest
from pathlib import Path

from gestor_tareas import GestorTareas, Tarea


class TestGestorTareas(unittest.TestCase):
    def test_crear_y_completar_tarea(self):
        tarea = Tarea("Revisar pipeline", "Alta")
        self.assertEqual(tarea.titulo, "Revisar pipeline")
        self.assertEqual(tarea.prioridad, "Alta")
        self.assertFalse(tarea.completada)

        tarea.marcar_completada()
        self.assertTrue(tarea.completada)

    def test_persistencia_en_json_con_archivo_temporal(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            ruta_temporal = Path(tmpdir) / "tareas_test.json"

            gestor_1 = GestorTareas(archivo_json=str(ruta_temporal))
            gestor_1.agregar_tarea("Probar JSON", "Media")
            gestor_1.completar_tarea(0)

            gestor_2 = GestorTareas(archivo_json=str(ruta_temporal))
            self.assertEqual(len(gestor_2.tareas), 1)
            self.assertEqual(gestor_2.tareas[0].titulo, "Probar JSON")
            self.assertTrue(gestor_2.tareas[0].completada)


if __name__ == "__main__":
    unittest.main()
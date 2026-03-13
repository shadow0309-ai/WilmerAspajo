# Entrada y Salida Segura
# Implementa el manejo de archivos usando with open y gestiona excepciones comunes de E/S.
#
#
import csv
import json
from .utils import validar_estudiante

class DataLoader:
    @staticmethod
    def cargar_csv(ruta):
        # Lee CSV y retorna lista de diccionarios validados.
        estudiantes = []
        try:
            with open(ruta, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for fila in reader:
                    try:
                        estudiantes.append(validar_estudiante(fila))
                    except ValueError as e:
                        print(f"Saltando registro: {e}")
            return estudiantes
        except FileNotFoundError:
            print("Error: Archivo no encontrado")
            return []

    @staticmethod
    def exportar_json(datos, ruta):
        """Escritura segura en formato JSON."""
        with open(ruta, 'w', encoding='utf-8') as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)
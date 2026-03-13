#
# Pruebas Unitarias (tests/test_processor.py)
# Uso de pytest para validar casos normales, extremos y listas vacías
#
#
import pytest
from ..processor import Processor

def test_calcular_estadisticas_lista_vacia():
    """Caso: Lista vacía"""
    assert Processor.obtener_estadisticas([]) == {}

def test_obtener_estadisticas_normal():
    """Caso: Valores normales"""
    data = [
        {"nombre": "Ana", "promedio": 8.5, "edad": 21, "carrera": "Ingeniería"},
        {"nombre": "Luis", "promedio": 7.5, "edad": 23, "carrera": "Física"}
    ]
    stats = Processor.obtener_estadisticas(data)
    assert stats["promedio_general"] == 8.0
    assert stats["total_estudiantes"] == 2

def test_filtrar_extremos():
    """Caso: Valores extremos"""
    data = [{"nombre": "X", "promedio": 10.0, "edad": 18, "carrera": "Z"}]
    # Filtro que no cumple nadie
    assert len(Processor.filtrar(data, min_prom=11)) == 0
    # Filtro que cumple exacto
    assert len(Processor.filtrar(data, min_prom=10)) == 1

#
# processor.py: Lógica de Procesamiento
# Funciones puras sin input() para garantizar la facilidad de testeo.
#
#
class Processor:
    @staticmethod
    def filtrar(estudiantes, min_prom=0, carrera=None, min_edad=0):
        """Filtra por promedio, carrera y edad mínima usando bucles y condicionales."""
        resultado = []
        for e in estudiantes:
            if e['promedio'] >= min_prom and e['edad'] >= min_edad:
                if not carrera or e['carrera'].lower() == carrera.lower():
                    resultado.append(e)
        return resultado

    @staticmethod
    def ordenar(estudiantes, criterio):
        """Opciones de ordenamiento: nombre, promedio, edad."""
        claves = {"1": "nombre", "2": "promedio", "3": "edad"}
        clave = claves.get(criterio, "nombre")
        # El orden de promedio y edad suele ser descendente por utilidad
        return sorted(estudiantes, key=lambda x: x[clave], reverse=(clave != "nombre"))

    @staticmethod
    def obtener_estadisticas(estudiantes):
        """Genera estadísticas básicas."""
        if not estudiantes:
            return {}
        
        promedios = [e['promedio'] for e in estudiantes]
        edades = [e['edad'] for e in estudiantes]
        carreras = [e['carrera'] for e in estudiantes]
        
        return {
            "promedio_general": round(sum(promedios) / len(estudiantes), 2),
            "total_estudiantes": len(estudiantes),
            "edad_maxima": max(edades),
            "edad_minima": min(edades),
            "conteo_por_carrera": {c: carreras.count(c) for c in set(carreras)}
        }

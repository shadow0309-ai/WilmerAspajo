#
#
# Menú Principal
# Maneja el bucle WHILE y la interacción CLI validando las entradas para evitar cierres abruptos.
#
#
from data_loader import DataLoader
from processor import Processor

def menu():
    estudiantes = []
    while True:
        print("\n--- MENÚ ACADÉMICO ---")
        print("1 - Cargar datos\n2 - Filtrar\n3 - Ordenar\n4 - Estadísticas\n5 - Exportar\n6 - Salir")
        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                estudiantes = DataLoader.cargar_csv("data/estudiantes.csv")
                print(f"Cargados {len(estudiantes)} registros")
            
            elif opcion == "2":
                p = float(input("Promedio mínimo: ") or 0)
                c = input("Carrera (Enter para todas): ")
                estudiantes = Processor.filtrar(estudiantes, min_prom=p, carrera=c)
                print(f"Registros tras filtro: {len(estudiantes)}")

            elif opcion == "3":
                print("1-Nombre, 2-Promedio, 3-Edad")
                crit = input("Criterio: ")
                estudiantes = Processor.ordenar(estudiantes, crit)
                
            elif opcion == "4":
                stats = Processor.obtener_estadisticas(estudiantes)
                print(stats)

            elif opcion == "5":
                DataLoader.exportar_json(Processor.obtener_estadisticas(estudiantes), "data/reporte.json")
                print("Exportado exitosamente")

            elif opcion == "6":
                break
        except ValueError as e:
            print(f"Entrada inválida: {e}. Intente de nuevo")

if __name__ == "__main__":
    menu()

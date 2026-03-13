# utils.py: Validación
# Separamos la validación de la lógica principal para asegurar la integridad de los datos antes del procesamiento.
#
#
#
def validar_estudiante(row):
    # 
    #Valida los datos de un estudiante.
    # Retorna el diccionario convertido o levanta ValueError.
    #
    nombre = row.get('nombre', '').strip()
    if not nombre:
        raise ValueError("El nombre no puede estar vacío")

    try:
        # Validación de edad: entero positivo
        edad = int(row['edad'])
        if edad <= 0:
            raise ValueError("La edad debe ser un entero positivo")
            
        # Validación de promedio: entre 0 y 10
        promedio = float(row['promedio'])
        if not (0 <= promedio <= 10):
            raise ValueError("El promedio debe estar entre 0 y 10")
            
    except (KeyError, ValueError) as e:
        raise ValueError(f"Datos inválidos para {nombre}: {e}")

    return {
        "nombre": nombre,
        "carrera": row['carrera'].strip(),
        "edad": edad,
        "promedio": promedio
    }

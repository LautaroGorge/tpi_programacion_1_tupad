# =====================================================================================
# TRABAJO PRÁCTICO INTEGRADOR de PROGRAMACIÓN I | TUPaD - UTN
# Grupo N°114 - Alumnos: Paula Ailen González (Comisión 7) y Lautaro Gorge (Comisión 9)
# =====================================================================================

# -------------------------------------------------------------------------------------
# PERSISTENCIA: Carga y Almacenamiento de Datos
# -------------------------------------------------------------------------------------

import csv

def cargar_datos(ruta_archivo): # Carga de datos del CSV
    """Función que carga los datos del archivo CSV."""
    lista_paises = []
    try:
        with open(ruta_archivo, mode='r', encoding='utf-8') as archivo:
            lector = csv.DictReader(archivo)
            
            for fila in lector:
                pais = {
                    "nombre": fila["nombre"].strip().title(),
                    "poblacion": int(fila["poblacion"]),
                    "superficie": int(fila["superficie"]),
                    "continente": fila["continente"].strip().title()
                }
                lista_paises.append(pais)
        print("¡Datos cargados exitosamente! /// INICIANDO EL PROGRAMA...\n")
    except FileNotFoundError:
        print(f"¡ERROR!: No se encontró el archivo en '{ruta_archivo}'.\n")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}\n")
        
    return lista_paises

def guardar_datos(ruta_archivo, lista_paises): # Almacenamiento de datos en el CSV
    """Guarda la lista de países actualizada en el archivo CSV."""
    try:
        with open(ruta_archivo, mode='w', encoding='utf-8', newline='') as archivo:
            campos = ["nombre", "poblacion", "superficie", "continente"]
            escritor = csv.DictWriter(archivo, fieldnames=campos)
            
            escritor.writeheader()
            escritor.writerows(lista_paises)
        print("¡Archivo CSV actualizado!\n")
    except Exception as e:
        print(f"¡ERROR!: No se pudieron guardar los datos en el archivo: {e}\n")
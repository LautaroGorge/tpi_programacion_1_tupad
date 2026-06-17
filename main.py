# =====================================================================================
# TRABAJO PRÁCTICO INTEGRADOR de PROGRAMACIÓN I | TUPaD - UTN
# Grupo N°114 - Alumnos: Paula Ailen González (Comisión 7) y Lautaro Gorge (Comisión 9)
# =====================================================================================

# -------------------------------------------------------------------------------------
# BLOQUE PRINCIPAL
# -------------------------------------------------------------------------------------

from persistencia import cargar_datos
from estadisticas import mostrar_estadisticas
from funciones_principales import agregar_pais, buscar_pais, actualizar_pais, filtrar_paises, ordenar_paises

def main():
    """Flujo principal del programa y menú de opciones."""

    ruta = "datos/datos_paises.csv" 
    paises = cargar_datos(ruta)

    while True: # Menú principal
        print("=" * 42)
        print("         INFORMACIÓN SOBRE PAÍSES")
        print("=" * 42)
        print("1. Agregar un nuevo país")
        print("2. Actualizar datos")
        print("3. Búsqueda por nombre")
        print("4. Filtrar países")
        print("5. Mostrar países")
        print("6. Estadísticas")
        print("7. Salir")
        print("=" * 42)
        try:
            opcion = int(input("\nIngrese una opción: "))

            match opcion:
                case 1:
                    agregar_pais(paises, ruta)
                case 2:
                    actualizar_pais(paises, ruta)
                case 3:
                    buscar_pais(paises)
                case 4:
                    filtrar_paises(paises)
                case 5:
                    ordenar_paises(paises)
                case 6:
                    mostrar_estadisticas(paises)
                case 7:
                    print("\n- PROGRAMA FINALIZADO -\n")
                    break
                case _:
                    print("¡ERROR!: Debe ingresar una opción entre 1 y 6.\n")

        except ValueError:
            print("¡ERROR!: Debe ingresar un número entero.\n")

if __name__ == "__main__": # Punto de entrada al programa
    main()
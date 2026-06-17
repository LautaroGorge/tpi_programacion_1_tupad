# =====================================================================================
# TRABAJO PRÁCTICO INTEGRADOR de PROGRAMACIÓN I | TUPaD - UTN
# Grupo N°114 - Alumnos: Paula Ailen González (Comisión 7) y Lautaro Gorge (Comisión 9)
# =====================================================================================

# -------------------------------------------------------------------------------------
# FUNCIONES DE ESTADÍSTICAS
# -------------------------------------------------------------------------------------

def mostrar_estadisticas(lista_paises): # Estadísticas
    """Opción 6 del menú: Calcula y muestra estadísticas generales del dataset."""
    
    if not lista_paises: # Control de lista vacía: Evita divisiones por 0 (cero)
        print("\n¡ATENCIÓN!: No hay países cargados.\n")
        return

    print("\n- Estadísticas -\n")

    # Variables para población mayor y menor: Se inicia con el primer país del dataset
    pais_mayor_pob = lista_paises[0]
    pais_menor_pob = lista_paises[0]

    # Acumuladores para los promedios
    total_poblacion = 0
    total_superficie = 0

    # Diccionario para contar países por continente
    conteo_continentes = {}

    # Procesamiento de datos
    for pais in lista_paises:
        # Acumuladores para promedios
        total_poblacion += pais["poblacion"]
        total_superficie += pais["superficie"]

        # Mayor población
        if pais["poblacion"] > pais_mayor_pob["poblacion"]:
            pais_mayor_pob = pais

        # Menor población
        if pais["poblacion"] < pais_menor_pob["poblacion"]:
            pais_menor_pob = pais

        # Contador de países por continente
        continentes_pais = pais["continente"].split("/") # .split("/") -> Separa los continentes Ejm.: Egipto ("África/Asia")
        
        for cont in continentes_pais:
            cont = cont.strip() # .strip() -> Borra espacios "en blanco" Ejm.: " África / Asia " = "África/Asia"
            if cont in conteo_continentes:
                conteo_continentes[cont] += 1
            else:
                conteo_continentes[cont] = 1

    # Promedios
    cantidad_total = len(lista_paises)
    promedio_pob = total_poblacion / cantidad_total
    promedio_sup = total_superficie / cantidad_total

    # Impresión en pantalla
    
    # Población
    print(f"/// Población ///")
    print(f"\nPaís con la MAYOR población: {pais_mayor_pob['nombre']} ({pais_mayor_pob['poblacion']} habitantes)")
    print(f"País con la MENOR Población: {pais_menor_pob['nombre']} ({pais_menor_pob['poblacion']} habitantes)")

    # Promedios
    print(f"\n/// Promedios ///")
    print(f"\nPromedio de población: {promedio_pob:.2f} habitantes")
    print(f"Promedio de superficie: {promedio_sup:.2f} km²")

    # Países por continente
    print(f"\n/// Cantidad de Países por Continente ///")
    continentes_ordenados = sorted(conteo_continentes.items(), key=lambda x: x[1], reverse=True) # Ordena la lista de mayor a menor
    print(f"\n| {'Continente':<15} | {'Países':<15} |")
    print("-" * 37)
    for continente, cantidad in continentes_ordenados:
        print(f"| {continente:<15} | {cantidad:<15} |")
    print()
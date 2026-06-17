# =====================================================================================
# TRABAJO PRÁCTICO INTEGRADOR de PROGRAMACIÓN I | TUPaD - UTN
# Grupo N°114 - Alumnos: Paula Ailen González (Comisión 7) y Lautaro Gorge (Comisión 9)
# =====================================================================================

# -------------------------------------------------------------------------------------
# FUNCIONES PRINCIPALES
# -------------------------------------------------------------------------------------

from persistencia import guardar_datos
from validaciones import buscar_duplicado, obtener_indice_pais

def agregar_pais(lista_paises, ruta_archivo): # Agregar país
    """Opción 1 del menú: Agrega un nuevo país a la lista y lo persiste en el CSV."""
    print("\n- Agregar un nuevo país -")

    respuesta = input("\n¿Desea agregar un nuevo país? ('S' para confirmar): ").lower()
    if respuesta == 's':
        while True:
            nombre = input("\nIngrese el nombre del país: ").strip().title()
            if not nombre:
                print("¡ERROR!: Debe ingresar un nombre.")
                continue
            if buscar_duplicado(lista_paises, nombre):
                print(f"¡ERROR!: El país '{nombre}' ya se encuentra en la lista.")
                continue
            break
            
        while True:
            poblacion_str = input("\nIngrese la población (solo números): ").strip()
            if not poblacion_str:
                print("¡ERROR!: La población no puede estar vacía.")
                continue
            try:
                poblacion = int(poblacion_str)
                if poblacion < 0:
                    print("¡ERROR!: La población no puede ser negativa.")
                    continue
                break
            except ValueError:
                print("¡ERROR!: Debe ingresar un número entero.")

        while True:
            superficie_str = input("\nIngrese la superficie en km² (solo números): ").strip()
            if not superficie_str:
                print("¡ERROR!: La superficie no puede estar vacía.")
                continue
            try:
                superficie = int(superficie_str)
                if superficie < 0:
                    print("¡ERROR!: La superficie no puede ser negativa.")
                    continue
                break
            except ValueError:
                print("¡ERROR!: Debe ingresar un número entero.")

        while True:
            continente = input("\nIngrese el nombre del continente: ").strip().title()
            if not continente:
                print("¡ERROR!: Debe ingresar un nombre.")
                continue
            break

        nuevo_pais = {
            "nombre": nombre,
            "poblacion": poblacion,
            "superficie": superficie,
            "continente": continente
        }
        lista_paises.append(nuevo_pais)
        print(f"\n¡Carga exitosa!: Se ha agregado '{nombre}' a la lista de países.")
        
        guardar_datos(ruta_archivo, lista_paises)
    else:
        print("\nAcción cancelada, volviendo al menú...\n")

def actualizar_pais(lista_paises, ruta_archivo): # Actualizar país
    """Opción 2 del menú: Modifica la población y/o la superficie de un país."""

    print("\n- Actualizar datos -\n")

    # Búsqueda
    while True:
        nombre_buscar = input("Ingrese el nombre (exacto) del país a modificar: ").strip()
        if not nombre_buscar:
            print("¡ERROR!: Debe ingresar un nombre para realizar la búsqueda.\n")
            continue
        break

    indice = obtener_indice_pais(lista_paises, nombre_buscar)
    
    if indice == -1:
        print(f"\n¡ATENCIÓN!: El país '{nombre_buscar}' no se encuentra en la lista.\n")
        return

    pais = lista_paises[indice]
    print(f"\nPaís seleccionado: {pais['nombre']} (Continente: {pais['continente']})")
    print(f"Datos actuales -> Población: {pais['poblacion']} | Superficie: {pais['superficie']} km²")

    # Población
    cambiar_pob = input("\n¿Desea modificar la población? ('S' para confirmar): ").strip().lower()
    if cambiar_pob == 's':
        while True:
            poblacion_str = input("\nIngrese la nueva población (solo números): ").strip()
            if not poblacion_str:
                print("¡ERROR!: La población no puede estar vacía.")
                continue
            try:
                nueva_poblacion = int(poblacion_str)
                if nueva_poblacion < 0:
                    print("¡ERROR!: La población no puede ser negativa.")
                    continue
                pais["poblacion"] = nueva_poblacion
                break
            except ValueError:
                print("¡ERROR!: Debe ingresar un número entero.")

    # Superficie
    cambiar_sup = input("\n¿Desea modificar la superficie? ('S' para confirmar): ").strip().lower()
    if cambiar_sup == 's':
        while True:
            superficie_str = input("\nIngrese la nueva superficie en km² (solo números): ").strip()
            if not superficie_str:
                print("¡ERROR!: La superficie no puede estar vacía.")
                continue
            try:
                nueva_superficie = int(superficie_str)
                if nueva_superficie < 0:
                    print("¡ERROR!: La superficie no puede ser negativa.")
                    continue
                pais["superficie"] = nueva_superficie
                break
            except ValueError:
                print("¡ERROR!: Debe ingresar un número entero.")

    # Modificaciones en el CSV
    if cambiar_pob == 's' or cambiar_sup == 's':
        lista_paises[indice] = pais
        print(f"\n¡Cambios guardados!")
        guardar_datos(ruta_archivo, lista_paises)
    else:
        print("\n- No se realizaron cambios -\n")

def buscar_pais(lista_paises): # Buscar país
    """Opción 3 del menú: Busca países por nombre (coincidencia parcial o exacta)."""
    print("\n- Buscar un país -")
    
    busqueda = input("\nIngrese el nombre del país a buscar: ").strip().lower()
    
    while not busqueda:
        print("¡ERROR!: Debe ingresar un nombre para realizar la búsqueda.")
        busqueda = input("\nIngrese el nombre del país a buscar: ").strip().lower()
    
    resultados = []
    for pais in lista_paises:
        if busqueda in pais["nombre"].lower():
            resultados.append(pais)
            
    if len(resultados) > 0:
        print(f"\nCoincidencia(s) encontrada(s): {len(resultados)}\n")
        print(f"| {'País':<20} | {'Continente':<20} | {'Población':<20} | {'Superficie (km²)':<20} |")
        print("-" * 93)
        for p in resultados:
            print(f"| {p['nombre']:<20} | {p['continente']:<20} | {p['poblacion']:<20} | {p['superficie']:<20} |")
        print()
    else:
        print(f"\n¡ATENCIÓN!: No se encontraron coincidencias.\n")

def filtrar_paises(lista_paises): # Filtrar países
    """Opción 4 del menú: Muestra los países filtrándolos por continente, rango de población y/o superficie."""

    print("\n- Filtrar Países -")
    print("\nPresione 'ENTER' si no desea aplicar el filtro.")

    # Filtro por Continente
    print("\n/// Filtrar por CONTINENTE")
    continente_filtro = input("\nIngrese el nombre (exacto) del continente: ").strip().title()

    # Filtro por Rango de Población
    pob_min = 0
    pob_max = float('inf')
    
    print("\n/// Filtrar por RANGO DE POBLACIÓN")

    aplicar_pob = input("\n¿Desea filtrar por rango de población? ('S' para confirmar): ").strip().lower()
    if aplicar_pob == 's':
        while True:
            try:
                min_str = input("\nIngrese población MÍNIMA: ").strip()
                pob_min = int(min_str) if min_str else 0
                if pob_min < 0:
                    print("¡ERROR!: La población mínima no puede ser negativa.")
                    continue
                break
            except ValueError:
                print("¡ERROR!: Debe ingresar un número entero.")

        while True:
            try:
                max_str = input("\nIngrese población MÁXIMA: ").strip()
                pob_max = int(max_str) if max_str else float('inf')
                if pob_max < pob_min:
                    print(f"¡ERROR!: La población máxima no puede ser menor que la mínima ({pob_min}).")
                    continue
                break
            except ValueError:
                print("¡ERROR!: Debe ingresar un número entero.")

    # Filtro por Rango de Superficie
    sup_min = 0
    sup_max = float('inf')
    
    print("\n/// Filtrar por RANGO DE SUPERFICIE")

    aplicar_sup = input("\n¿Desea filtrar por rango de superficie en km²? ('S' para confirmar): ").strip().lower()
    if aplicar_sup == 's':
        while True:
            try:
                min_str = input("\nIngrese superficie MÍNIMA: ").strip()
                sup_min = int(min_str) if min_str else 0
                if sup_min < 0:
                    print("¡ERROR!: La superficie mínima no puede ser negativa.")
                    continue
                break
            except ValueError:
                print("¡ERROR!: Debe ingresar un número entero.")

        while True:
            try:
                max_str = input("\nIngrese superficie MÁXIMA: ").strip()
                sup_max = int(max_str) if max_str else float('inf')
                if sup_max < sup_min:
                    print(f"¡ERROR!: La superficie máxima no puede ser menor que la mínima ({sup_min}).")
                    continue
                break
            except ValueError:
                print("¡ERROR!: Debe ingresar un número entero.")

    # Filtrado
    resultados = []

    for pais in lista_paises:
        cumple_continente = True
        if continente_filtro and continente_filtro not in pais["continente"]:
            cumple_continente = False

        cumple_poblacion = pob_min <= pais["poblacion"] <= pob_max

        cumple_superficie = sup_min <= pais["superficie"] <= sup_max

        if cumple_continente and cumple_poblacion and cumple_superficie:
            resultados.append(pais)

    # Impresión en pantalla
    if len(resultados) > 0:
        print(f"\nPaís(es) encontrado(s): {len(resultados)}\n")
        print(f"| {'País':<20} | {'Continente':<20} | {'Población':<20} | {'Superficie (km²)':<20} |")
        print("-" * 93)
        for p in resultados:
            print(f"| {p['nombre']:<20} | {p['continente']:<20} | {p['poblacion']:<20} | {p['superficie']:<20} |")
        print()
    else:
        print("\n¡ATENCIÓN!: No se encontraron países que coincidan con los filtros ingresados.\n")

def ordenar_paises(lista_paises): # Ordenar y mostrar países
    """Opción 5 del menú: Ordena y muestra los países por nombre, población o superficie."""

    print("\n- Ordenar y mostrar países -\n")

    print("1. Por orden alfabético (A-Z)")
    print("2. Por cantidad de población")
    print("3. Por tamaño de superficie")
    
    while True:
        try:
            opcion = int(input("\nIngrese una opción: "))
            if opcion not in [1, 2, 3]:
                print("¡ERROR!: Debe ingresar una opción entre 1 y 3.")
                continue
            break
        except ValueError:
            print("¡ERROR!: Debe ingresar un número entero.")

    descendente = False 

    if opcion in [2, 3]:
        print("\nSeleccione el sentido: \n")
        print("1. Ascendente (menor -> mayor)")
        print("2. Descendente (mayor -> menor)")
        while True:
            try:
                sentido = int(input("\nIngrese una opción: "))
                if sentido not in [1, 2]:
                    print("¡ERROR!: Debe ingresar 1 o 2.")
                    continue
                if sentido == 2:
                    descendente = True
                break
            except ValueError:
                print("¡ERROR!: Debe ingresar un número entero.")

    # Ordenamiento
    if opcion == 1:
        lista_ordenada = sorted(lista_paises, key=lambda x: x["nombre"])
    elif opcion == 2:
        lista_ordenada = sorted(lista_paises, key=lambda x: x["poblacion"], reverse=descendente)
    elif opcion == 3:
        lista_ordenada = sorted(lista_paises, key=lambda x: x["superficie"], reverse=descendente)

    # Impresión en pantalla
    print(f"\n| {'País':<20} | {'Continente':<20} | {'Población':<20} | {'Superficie (km²)':<20} |")
    print("-" * 93)
    for p in lista_ordenada:
        print(f"| {p['nombre']:<20} | {p['continente']:<20} | {p['poblacion']:<20} | {p['superficie']:<20} |")
    print()
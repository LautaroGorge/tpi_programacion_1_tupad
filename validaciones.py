# =====================================================================================
# TRABAJO PRÁCTICO INTEGRADOR de PROGRAMACIÓN I | TUPaD - UTN
# Grupo N°114 - Alumnos: Paula Ailen González (Comisión 7) y Lautaro Gorge (Comisión 9)
# =====================================================================================

# -------------------------------------------------------------------------------------
# FUNCIONES DE VALIDACIÓN / VERIFICACIÓN
# -------------------------------------------------------------------------------------

def buscar_duplicado(paises: list, nombre: str) -> bool: # Buscar duplicados
    """Verifica si el país ingresado ya se encuentra en la lista."""
    for pais in paises:
        if pais["nombre"].lower() == nombre.lower(): 
            return True
    return False

def obtener_indice_pais(paises: list, nombre: str) -> int: # Obtener índice
    """Busca un país por su nombre exacto (ignorando mayúsculas)
    y devuelve el índice si lo encuentra, o -1 si no existe."""
    
    for i in range(len(paises)):
        if paises[i]["nombre"].lower() == nombre.lower():
            return i
    return -1
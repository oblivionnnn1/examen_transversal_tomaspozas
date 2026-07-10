planes = {
'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
'F003': ['Plan Estudiante', 'trimestral', 3, False, True,'tarde'],
'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
}

inscripciones = {
'F001': [14990, 30],
'F002': [22990, 10],
'F003': [39990, 0],
'F004': [35990, 6],
'F005': [159990, 2],
'F006': [18990, 15],
}

def cupos_tipo(tipo, planes, inscripciones):
    total_cupos = 0
    tipo_buscado = tipo.strip().lower()
    for codigo_plan, datos_plan in planes.items():
        tipo_actual = datos_plan[1].strip().lower()
        if tipo_actual == tipo_buscado:
            if codigo_plan in inscripciones:
                cupos_disponibles = inscripciones[codigo_plan][1]
                total_cupos += cupos_disponibles
    print(f"\nEl total de cupos disponibles es: {total_cupos}")

def busqueda_precio(p_min, p_max, planes, inscripciones):
    resultados = []
    for codigo, datos_inscripcion in inscripciones.items():
        precio = datos_inscripcion[0]
        cupos = datos_inscripcion[1]
        if p_min <= precio <= p_max and cupos > 0:
            nombre_plan = planes[codigo][0]
            formato = f"{nombre_plan}--{codigo}"
            resultados.append(formato)

    if len(resultados) > 0:
        resultados.sort()
        print(f"Los planes encontrados son: {resultados}")
    else:
        print("No hay planes en ese rango de precios.")

def buscar_codigo(codigo, inscripciones):
    codigo_limpio = codigo.strip().upper()
    if codigo_limpio in inscripciones:
        return True
    else:
        return False

def actualizar_precio(codigo, nuevo_precio, inscripciones):
    codigo_limpio = codigo.strip().upper()
    if buscar_codigo(codigo_limpio, inscripciones):
        inscripciones[codigo_limpio][0] = nuevo_precio
        return True
    else:
        return False
    
def validar_codigo(codigo, inscripciones):
    if not codigo.strip():
        return False
    if codigo.strip().upper() in inscripciones:
        return False
    return True

def validar_nombre(nombre):
    return len(nombre.strip()) > 0

def validar_tipo(tipo):
    return tipo.strip().lower() in ["mensual", "trimestral", "anual"]

def validar_duracion(duracion):
    return duracion > 0

def validar_acceso_piscina(acceso):
    return acceso.strip().lower() in ['s', 'n']

def validar_incluye_clases(incluye):
    return incluye.strip().lower() in ['s', 'n']

def validar_horario(horario):
    return len(horario.strip()) > 0

def validar_precio(precio):
    return precio > 0

def validar_cupos(cupos):
    return cupos >= 0


def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos, planes, inscripciones):
    codigo_limpio = codigo.strip().upper()
    if codigo_limpio in inscripciones:
        return False
    bool_piscina = True if acceso_piscina.strip().lower() == 's' else False
    bool_clases = True if incluye_clases.strip().lower() == 's' else False
    
    planes[codigo_limpio] = [
        nombre.strip(), 
        tipo.strip().lower(), 
        duracion, 
        bool_piscina, 
        bool_clases, 
        horario.strip()
    ]
    inscripciones[codigo_limpio] = [precio, cupos]
    return True

def eliminar_plan(codigo, planes, inscripciones):
    codigo_limpio = codigo.strip().upper()
    if buscar_codigo(codigo_limpio, inscripciones):
        del planes[codigo_limpio]
        del inscripciones[codigo_limpio]
        return True
    else:
        return False
    
def leer_opcion():
    try:
        opcion = int(input("SELECCIONE UNA OPCIÓN: "))
        if 1 <= opcion <= 6:
            return opcion
        else:
            return 0
    except ValueError:
        return 0 

def menu():
    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por tipo de plan")
        print("2. Búsqueda de planes por rango de precio")
        print("3. Actualizar precio de plan")
        print("4. Agregar plan")
        print("5. Eliminar plan")
        print("6. Salir")
        print("====================================")
        
        opcion = leer_opcion()
           
        if opcion == 1:
            tipo_ingresado = input("\nINGRESE EL TIPO DE PLAN: ")
            cupos_tipo(tipo_ingresado, planes, inscripciones)
        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        busqueda_precio(p_min, p_max, planes, inscripciones)
                        break
                    else:
                        print("Los precios deben ser mayores o iguales a cero, y el mínimo menor o igual al máximo.")
                except ValueError:
                    print("Debe ingresar valores enteros")
        elif opcion == 3:
            while True:
                codigo_ingresado = input("Ingrese código del plan: ")
                while True:
                    try:
                        nuevo_precio = int(input("Ingrese nuevo precio: "))
 
                        if nuevo_precio > 0:
                            break 
                        else:
                            print("El precio debe ser un número positivo.")
                    except ValueError:
                        print("Debe ingresar un valor entero.")
                
                fue_actualizado = actualizar_precio(codigo_ingresado, nuevo_precio, inscripciones)
                if fue_actualizado == True:
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                respuesta = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if respuesta == 'n':
                    break 
        elif opcion == 4:
            codigo = input("Ingrese código del plan: ")
            nombre = input("Ingrese nombre del plan: ")
            tipo = input("Ingrese tipo (mensual/trimestral/anual): ")
            duracion_str = input("Ingrese duración (meses): ")
            acceso_piscina = input("¿Incluye acceso a piscina? (s/n): ")
            incluye_clases = input("¿Incluye clases grupales? (s/n): ")
            horario = input("Ingrese horario: ")
            precio_str = input("Ingrese precio: ")
            cupos_str = input("Ingrese cupos: ")
            try:
                duracion = int(duracion_str)
                precio = int(precio_str)
                cupos = int(cupos_str)
            except ValueError:
                print("Error: La duración, el precio y los cupos deben ser números enteros.")
                continue

            if not validar_codigo(codigo, inscripciones):
                print("ERROR: El código no puede estar vacío y no debe existir previamente.")
            elif not validar_nombre(nombre):
                print("ERROR: El nombre no puede estar vacío.")
            elif not validar_tipo(tipo):
                print("ERROR: El tipo debe ser 'mensual', 'trimestral' o 'anual'.")
            elif not validar_duracion(duracion):
                print("ERROR: La duración debe ser un número entero mayor que cero.")
            elif not validar_acceso_piscina(acceso_piscina):
                print("ERROR: Acceso a piscina debe ser 's' o 'n'.")
            elif not validar_incluye_clases(incluye_clases):
                print("ERROR: Inclusión de clases debe ser 's' o 'n'.")
            elif not validar_horario(horario):
                print("ERROR: El horario no puede estar vacío.")
            elif not validar_precio(precio):
                print("ERROR: El precio debe ser un número entero mayor que cero.")
            elif not validar_cupos(cupos):
                print("ERROR: Los cupos deben ser un número entero mayor o igual a cero.")
            else:
                fue_agregado = agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos, planes, inscripciones)
                if fue_agregado == True:
                    print("Plan agregado")
                else:
                    print("El código ya existe")
        elif opcion == 5:
            codigo_ingresado = input("Ingrese código del plan a eliminar: ")
            fue_eliminado = eliminar_plan(codigo_ingresado, planes, inscripciones)
            if fue_eliminado == True:
                print("Plan eliminado") 
            else:
                print("El código no existe")
        elif opcion == 6:
            print("\nPrograma finalizado...")
            break
        else:
            print("Debe seleccionar una opción válida")
            
            
menu()
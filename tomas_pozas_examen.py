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
    print(f"El total de cupos disponibles es: {total_cupos}")


def leer_opcion():
    try:
        opcion = int(input("SELECCIONE UNA OPCIÓN: "))
        return opcion
    except ValueError:
        opcion = 0
        print("Debe seleccionar una opción válida")  
        
def menu():
    while True:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por tipo de plan")
        print("2. Búsqueda de planes por rango de precio")
        print("3. Actualizar precio de plan")
        print("4. Agregar plan")
        print("5. Eliminar plan")
        print("6. Salir")
        opcion = leer_opcion()   
        if opcion == 1:
            tipo_ingresado = input("INGRESE EL TIPO DE PLAN: ")
            cupos_tipo(tipo_ingresado, planes, inscripciones)
        elif opcion == 6:
            print("\n\n\nPrograma finalizado.")
            break
        else:
            print("SELECCIONE UNA OPCION DEL 1 AL 6")
                   
menu()
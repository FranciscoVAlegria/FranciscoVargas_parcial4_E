def validar_descripcion(descripcion):
    if descripcion.strip() == "":
        return False
    return True

def validar_prioridad(prioridad):
    if 1 <= prioridad <= 10:
        return True
    return False

def validar_tiempo(tiempo):
    if tiempo > 0:
        return True
    return False

def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar tarea")
    print("2. Buscar tarea")
    print("3. Eliminar tarea")
    print("4. Actualizar estado")
    print("5. Mostrar tareas")
    print("6. Salir")
    print("=====================================")

def solicitar_opcion():
    while True:
        try:
            opcion = int(input("Elija una opción (1-6): "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Por favor, ingrese un número válido del 1 al 6.")
        except ValueError:
            print("Entrada inválida. Debe ingresar un número entero.")

def agregar_tarea(lista_tareas):
    
    descripcion = input("Ingrese la descripción de la tarea: ")
    
    if not validar_descripcion(descripcion):
        print("Error: La descripción no puede estar vacía ni contener solo espacios.")
        return

    try:
        prioridad = int(input("Ingrese la prioridad (número entero del 1 al 10): "))
        if not validar_prioridad(prioridad):
            print("Error: La prioridad debe ser un número entero entre 1 y 10.")
            return
    except ValueError:
        print("Error: La prioridad debe ser un número entero.")
        return

    try:
        tiempo = float(input("Ingrese el tiempo estimado (número decimal en horas): "))
        if not validar_tiempo(tiempo):
            print("Error: El tiempo estimado debe ser un número decimal mayor que cero.")
            return
    except ValueError:
        print("Error: El tiempo estimado debe ser un número válido.")
        return

    nueva_tarea = {
        "descripcion": descripcion,
        "prioridad": prioridad,
        "tiempo_estimado": tiempo,
        "completada": False
    }
    lista_tareas.append(nueva_tarea)
    print("¡Tarea registrada con éxito!")

def buscar_tarea(lista_tareas, descripcion_buscar):
    for i in range(len(lista_tareas)):
        if lista_tareas[i]["descripcion"].strip().lower() == descripcion_buscar.strip().lower():
            return i
    return -1

def actualizar_estado(lista_tareas):
    for tarea in lista_tareas:
        if tarea["prioridad"] >= 5:
            tarea["completada"] = True
        else:
            tarea["completada"] = False

def mostrar_tareas(lista_tareas):
    actualizar_estado(lista_tareas)
    
    if len(lista_tareas) == 0:
        print("No hay tareas registradas en el sistema.")
        return

    print("\n=== LISTA DE TAREAS ===")
    for tarea in lista_tareas:
        print(f"Descripción: {tarea['descripcion']}")
        print(f"Prioridad: {tarea['prioridad']}")
        print(f"Tiempo estimado: {tarea['tiempo_estimado']}")
        
        if tarea["completada"]:
            print("Estado: COMPLETADA")
        else:
            print("Estado: PENDIENTE")
        print("********************************************")
import funciones as fn

def programa_principal():
    coleccion_tareas = []

    opcion = 0
    
    while opcion != 6:
        fn.mostrar_menu()
        opcion = fn.solicitar_opcion()
        
        if opcion == 1:
            fn.agregar_tarea(coleccion_tareas)
            
        elif opcion == 2:
            desc_buscar = input("Ingrese la descripción de la tarea a buscar: ")
            posicion = fn.buscar_tarea(coleccion_tareas, desc_buscar)
            
            if posicion != -1:
                tarea_encontrada = coleccion_tareas[posicion]
                print(f"Tarea encontrada en la posición/índice: {posicion}")
                print(f"Descripción: {tarea_encontrada['descripcion']}")
                print(f"Prioridad: {tarea_encontrada['prioridad']}")
                print(f"Tiempo estimado: {tarea_encontrada['tiempo_estimado']} horas")
                estado_texto = "COMPLETADA" if tarea_encontrada['completada'] else "PENDIENTE"
                print(f"Estado actual: {estado_texto}")
            else:
                print("Tarea no encontrada.")
                
        elif opcion == 3:
            desc_eliminar = input("Ingrese la descripción de la tarea a eliminar: ")
            posicion = fn.buscar_tarea(coleccion_tareas, desc_eliminar)
            
            if posicion != -1:
                coleccion_tareas.pop(posicion)
                print("La tarea fue eliminada correctamente.")
            else:
                print(f"La tarea '{desc_eliminar}' no se encuentra registrada.")
                
        elif opcion == 4:
            fn.actualizar_estado(coleccion_tareas)
            print("Estados actualizados de manera global en base a las prioridades.")
            
        elif opcion == 5:
            fn.mostrar_tareas(coleccion_tareas)
            
    print("“Gracias por usar el sistema. Vuelva Pronto”")

programa_principal()
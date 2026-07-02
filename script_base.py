"""
Sistema de Gestión de Tareas (To-Do List) - CONSOLA
----------------------------------------------------
Este script funciona correctamente, PERO mezcla a propósito:
- Los datos (la lista de tareas)
- La lógica de negocio (agregar, completar, eliminar)
- La interfaz con el usuario (print, input, menús)

Tu trabajo en el Skill Challenge 1 es reorganizar este código en módulos
separados (datos.py, logica.py, interfaz.py, main.py), sin cambiar
el comportamiento que ve el usuario final.

NOTA: este script tampoco maneja errores (por ejemplo, si el usuario
escribe texto en vez de un número, el programa se cae). Parte de tu
reto también es corregir eso.
"""

from controller import TaskController
from utils import get_option

def show_menu():
    print("\n===== SISTEMA DE TAREAS =====")
    print("1. Agregar tarea")
    print("2. Ver tareas")
    print("3. Completar tarea")
    print("4. Eliminar tarea")
    print("5. Salir")


def main():
    controller = TaskController()

    execute_option = {
        '1': controller.add_task,
        '2': controller.show_tasks,
        '3': controller.finish_task,
        '4': controller.deleted_task,
    }

    while True:
        show_menu()
        option = get_option("Elige una opción: ")

        if option == '5':
            print('¡Hasta luego!')
            break

        if option not in execute_option:
            print('\n** Opción no válida, intenta de nuevo. **')
            continue

        execute_option[option]()

if __name__ == "__main__":
    main()

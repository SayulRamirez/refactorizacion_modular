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

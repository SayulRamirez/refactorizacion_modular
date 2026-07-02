from models import Task
from service import TasksService
from utils import get_description, get_id


class TaskController:
    """
    Controlador para manejar las solicitudes del cliente.
    """
    
    def __init__(self):
        self.service: TasksService = TasksService()

    def add_task(self):
        description = get_description()
        result = self.service.add(Task(description))

        print(f"Tarea '{description}' agregada correctamente" 
                if result else
                'Error al agregar la tarea, intente de nuevo')
        
    def show_tasks(self):
        tasks = self.service.get_all()

        if tasks:
            print("\n--- Lista de tareas ---")
            for task in tasks:
                print(task)
        else:
            print('No hay tareas registradas.')
    
    def finish_task(self):
        self.show_tasks()
        id = get_id("\nIngresa el número de la tarea a completar: ")
        result = self.service.completed(id)
        print(f"Tarea '{result.description}' marcada como completada."
              if result else 
              f"No se encontró la tarea con id: {id}")
    
    def deleted_task(self):
        self.show_tasks()
        id = get_id("\nIngresa el número de la tarea a eliminar: ")
        result = self.service.delete(id)
        print(f"Tarea '{result.description}' eliminada."
              if result else 
              f"No se encontró la tarea con id: {id}")
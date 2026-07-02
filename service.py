from models import Task
from repository import TaskRepository


class TasksService:
    """
    Servicio de tarea para la conexión con el repositorio.
    """
    
    def __init__(self):
        self.repository: TaskRepository = TaskRepository()

    def add(self, task: Task) -> bool:
        return self.repository.add(task)
    
    def get_all(self) -> list[Task]:
        return self.repository.get_all()

    def completed(self, id: int) -> Task | None:
        return self.repository.completed(id)
    
    def delete(self, id: int) -> Task | None:
        return self.repository.delete(id)
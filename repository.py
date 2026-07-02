from models import Status, Task


class TaskRepository:
    """
    Gestiona el almacenamiento en memoria de las tareas y sus operaciones CRUD.
    Utiliza una lista interna para simular una base de datos y autoincrementa los IDs.
    """
    
    def __init__(self):
        self.tasks: list[Task] = []
        self.count_id = 1

    def add(self, task: Task) -> bool:
        if task:
            task.id = self.count_id
            self.tasks.append(task)
            self.count_id += 1
            return True
        return False
    
    def get_all(self) -> list[Task]:
        return self.tasks.copy()

    def completed(self, id: int) -> Task | None:
        for task in self.tasks:
            if task.id == id:
                task.status = Status.COMPLETE
                return task
        return None
    
    def delete(self, id: int) -> Task | None:
        for index, task in enumerate(self.tasks):
            if task.id == id:
                return self.tasks.pop(index)
        return None
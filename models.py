from dataclasses import dataclass
from enum import Enum
from typing import Optional

class Status(Enum):
    COMPLETE = '✔ Completada'
    PENDING = '✘ Pendiente'
    # IN_PROGRESS = 'En curso'

@dataclass
class Task:
    description: str
    status: Optional[Status] = Status.PENDING
    id: Optional[int] = None

    def __str__(self):
        if self.id:
            return f"ID: {self.id} \t-\t DESCRIPCIÓN: {self.description} \t-\t ESTATUS: {self.status.value}"
        return f"DESCRIPCIÓN: {self.description} \t-\t ESTATUS: {self.status.value}"
    
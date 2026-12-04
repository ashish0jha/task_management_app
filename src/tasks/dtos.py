from pydantic import BaseModel
from typing import Optional

class Tasks(BaseModel):

    title: str
    description: str
    is_completed: bool = False

class update_task_schema(BaseModel):

    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = False
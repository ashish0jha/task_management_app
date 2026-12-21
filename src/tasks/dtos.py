from pydantic import BaseModel
from typing import Optional

class Tasks(BaseModel):

    title: str
    description: str
    is_completed: bool = False
    user_id: int | None = 0

class update_task_schema(BaseModel):

    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = False

class task_response_schema(BaseModel):

    id: int
    title: str
    description: str
    is_completed: bool
    user_id: int
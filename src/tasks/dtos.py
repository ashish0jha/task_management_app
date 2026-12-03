from pydantic import BaseModel

class Tasks(BaseModel):

    title: str
    description: str
    is_completed: bool = False
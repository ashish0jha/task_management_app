from src.tasks.dtos import Tasks
from sqlalchemy.orm import Session
from src.tasks.models import Task_model
from fastapi import HTTPException

def create_task(task:Tasks, db:Session) :

    data = task.model_dump()
    new_task = Task_model(**data)

    db.add(new_task)
    db.commit()

    return {"message":"Tasks created successfully","which":task}

def get_all_tasks(db:Session):
    tasks = db.query(Task_model).all()

    return {"message":"All tasks fetched", "tasks":tasks}

def get_specific_task(task_id:int, db:Session):
    one_task = db.query(Task_model).get(task_id)

    if not one_task:
        raise HTTPException(404, detail="This particular id not exist")

    return {"message":"Found the id", "task":one_task}
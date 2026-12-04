from src.tasks.dtos import Tasks, update_task_schema
from sqlalchemy.orm import Session
from src.tasks.models import Task_model
from fastapi import HTTPException

def create_task(task:Tasks, db:Session) :

    data = task.model_dump()
    new_task = Task_model(**data)

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return {"message":"Tasks created successfully","which":new_task}

def get_all_tasks(db:Session):
    tasks = db.query(Task_model).all()

    return {"message":"All tasks fetched", "tasks":tasks}

def get_specific_task(task_id:int, db:Session):
    one_task = db.query(Task_model).get(task_id)

    if not one_task:
        raise HTTPException(404, detail="This particular id not exist")

    return {"message":"Found the id", "task":one_task}

def update_task(task_id:int, data:update_task_schema, db:Session):
    one_task = db.query(Task_model).get(task_id)
    if not one_task:
        raise HTTPException(404, detail="Task not found")

    new_task = data.model_dump(exclude_unset=True)

    for key,value in new_task.items():
        setattr(one_task,key,value)

    db.commit()
    db.refresh(one_task)
    
    return {"Updated":one_task}

def delete_task_controller(task_id: int, db: Session):
    one_task = db.query(Task_model).get(task_id)
    if not one_task:
        raise HTTPException(404, "Task is not found")

    db.delete(one_task)
    db.commit()

    return "deleted Successfully"
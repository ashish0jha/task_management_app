from fastapi import FastAPI
from src.utils.db import Base, engine
from src.tasks.models import Task_model

Base.metadata.create_all(engine)

app = FastAPI(title='Task Management App', description='This is app from a beginner')

@app.get("/")
def task_management():
    return {
        "message":"Welcome on Task Management app"
    }
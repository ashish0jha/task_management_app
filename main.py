from fastapi import FastAPI
from src.utils.db import Base, engine
from src.tasks.routers import task_routes

Base.metadata.create_all(engine)

app = FastAPI(title='Task Management App', description='This is app from a beginner')

app.include_router(task_routes)
from fastapi import FastAPI

app = FastAPI(title='Task Management App', description='This is app from a beginner')

@app.get("/")
def task_management():
    return {
        "message":"Welcome on Task Management app"
    }
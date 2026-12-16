from fastapi import FastAPI
from task_management_app.utils.db import Base, engine
from task_management_app.tasks.models import TaskModel
from task_management_app.tasks.router import task_routes

Base.metadata.create_all(engine)

app = FastAPI(
    title="Task Management App",
    description="A simple task management application",
    version="1.0.0",
)

app.include_router(task_routes)

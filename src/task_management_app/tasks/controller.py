from task_management_app.tasks.dtos import TaskSchema
from sqlalchemy.orm import Session
from task_management_app.tasks.models import TaskModel
from fastapi import HTTPException


def create_task(body: TaskSchema, db: Session):
    data = body.model_dump()
    new_task = TaskModel(
        title=data["title"],
        description=data["description"],
        is_completed=data["is_completed"],
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


def get_tasks(db: Session):
    tasks = db.query(TaskModel).all()
    return tasks


def get_task_by_id(task_id: int, db: Session):
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if task:
        return task
    else:
        raise HTTPException(status_code=404, detail="Task not found")


def update_task(task_id: int, body: TaskSchema, db: Session):
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if task:
        data = body.model_dump()
        for field, value in data.items():
            setattr(task, field, value)
        db.commit()
        db.refresh(task)
        return task
    else:
        raise HTTPException(status_code=404, detail="Task not found")


def delete_task(task_id: int, db: Session):
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if task:
        db.delete(task)
        db.commit()
        return None
    else:
        raise HTTPException(status_code=404, detail="Task not found")

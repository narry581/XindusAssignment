from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..deps import get_current_user, get_db
from ..models import Task
from ..schemas import TaskCreate

router = APIRouter()
@router.post("/tasks")
def create_task(task: TaskCreate, user=Depends(get_current_user), db: Session = Depends(get_db)):
    t = Task(title=task.title, owner_id=user.id)
    db.add(t)
    db.commit()
    return t
@router.get("/tasks")
def list_tasks(user=Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Task).filter(Task.owner_id == user.id).all()

from db.tables import Task, TaskCreate, TaskPublic, TaskUpdate, Project, ProjectPublicTask, ProjectPublic
from fastapi import APIRouter, HTTPException, Depends, Query
from sqlmodel import select, Session
from db.database import get_session
from routers.projects import get_project
from typing import Annotated


router = APIRouter(
    prefix='/tasks',
    tags=['task'],
    responses={404: {'message': 'not found'}}
)

db_session = Annotated[Session, Depends(get_session)]

@router.get('/all', response_model=list[TaskPublic])
def get_all_task(
    session: db_session,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 100 ,
):
    tasks = session.exec(
        select(Task).offset(offset).limit(limit)
        ).all()

    return tasks

@router.get('/{task_id}', response_model=TaskPublic)
def get_task_by_id(task_id: int, session: db_session):
    task = session.exec(
        select(Task).where(Task.id == task_id)
        ).one_or_none()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    
    return task
    
@router.get('/project/{task_id}', response_model= ProjectPublic | ProjectPublicTask)
def get_project_details_by_task(
    task_id: int,
    session: db_session,
    show_tasks: Annotated[bool, Query(description='Show tasks')] = False
    ):
    task = get_task_by_id(task_id, session)
    project = session.exec(select(Project).where(Project.id == task.project_id)).one_or_none()
    if not show_tasks:
        return ProjectPublic.model_validate(project)
        
    return ProjectPublicTask.model_validate(project)

@router.post('/create', response_model=TaskPublic, status_code=201)
def create_task(task: TaskCreate, session: db_session):
    db_task = Task.model_validate(task)
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

@router.patch('/update/{task_id}', response_model=TaskPublic)
def update_task(task_id: int, task: TaskUpdate, session: db_session):
    task_db = get_task_by_id(task_id, session)
    task_data = task.model_dump(exclude_unset=True)
    task_db.sqlmodel_update(task_data)
    session.add(task_db)
    session.commit()
    session.refresh(task_db)
    
    return task_db

@router.delete('/delete/{task_id}')
def delete_task(task_id: int, session: db_session):
    task_db = get_task_by_id(task_id, session)
    session.delete(task_db)
    session.commit()
    return {'ok': True}
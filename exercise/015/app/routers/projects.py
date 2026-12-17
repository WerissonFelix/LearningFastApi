from db.tables import ProjectCreate, ProjectPublic, ProjectUpdate, Project, TaskPublicProject
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlmodel import Session, select
from typing import Annotated
from db import database
router = APIRouter(
    prefix='/projects',
    tags=['project'],
    responses={404: {"description": "not found"}}
)

db_session = Annotated[Session, Depends(database.get_session)]

@router.get('/', response_model=list[ProjectPublic])
def get_all_projects(
    session: db_session,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(le=100)] = 100
):
    projects = session.exec(
        select(Project).offset(offset).limit(limit)
        ).all()
    
    return projects

@router.get('/{project_id}', response_model=ProjectPublic)
def get_project(project_id: int, session: db_session):
    
    project = session.exec(select(Project).where(Project.id == project_id)).one_or_none()
    
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    
    return project

@router.get('/tasks/{project_id}', response_model=list[TaskPublicProject])
def get_tasks_from_project(project_id: int, session: db_session):
    project = get_project(project_id, session)
    return project.tasks
       
@router.post('/create', response_model=ProjectPublic, status_code=201)
def create_project(project: ProjectCreate, session: db_session):
    db_project = Project.model_validate(project)
    session.add(db_project)
    session.commit()
    session.refresh(db_project)
    return db_project


@router.patch('/update/{project_id}', response_model=ProjectPublic)
def uptade_project(
    project_id:int,
    project: ProjectUpdate,
    session: db_session
):
    project_db =  get_project(project_id, session)
    project_data = project.model_dump(exclude_unset=True)
    project_db.sqlmodel_update(project_data)
    session.add(project_db)
    session.commit()
    session.refresh(project_db)
    return project_db

@router.delete('/delete/{project_id}')
def delete_project(project_id: int, session: db_session):
    project = get_project(project_id, session)
    session.delete(project)
    session.commit()
    return {"ok": True}
    



    
    

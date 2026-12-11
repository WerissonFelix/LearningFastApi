from fastapi import APIRouter, Depends, Query, HTTPException
from ..db.database import create_db_and_tables, get_session
from sqlmodel import Session, select
from typing import Annotated
from ..db import tables

router = APIRouter(
    prefix='/projects',
    tags=['project'],
    responses={404: {"description": "not found"}}
)

db_session = Annotated[Session, Depends(get_session)]

@router.get('/', response_model=list[tables.ProjectPublic])
async def get_all_projects(
    session: db_session,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100
):
    projects = session.exec(
        select(tables.Project).offset(offset).limit(limit)
        ).all()
    
    return projects

@router.get('/{project_id}')
async def get_project(project_id: int, session: db_session):
    with tables.Project as Project:
        project = session.exec(select(Project).where(Project.id == project_id)).one()
        
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        
        return project
    
@router.post('/create', response_model=tables.ProjectPublic)
async def create_project(project: tables.Project, session: db_session):
    db_project = tables.Project.model_validate(project)
    session.add(db_project)
    session.commit()
    session.refresh(db_project)
    return db_project
    

    
    

from sqlmodel import SQLModel, select,  Field

from typing import Annotated

from main import app

class ProjectBase(SQLModel):
    name: str = Field(index=True, unique=True)
    description: str | None = None 
    
class Project(ProjectBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    
class ProjectPublic(ProjectBase):
    id: int
    
class ProjectCreate(ProjectBase):
    pass
    
class ProjectUpdate(ProjectBase):
    name: str | None = None
    description: str | None = None
    
class TaskBase(SQLModel):
    project_id: int = Field(foreign_key="project.id")
    description: str | None = None
    completed: bool = False
    title: str

class Task(TaskBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    
class TaskPublic(TaskBase):
    id: int
    project_id: int

class TaskCreate(TaskBase):
    pass
    
class TaskUpdate(TaskBase):
    project_id: int | None = None 
    description: str | None = None
    completed: bool | None = None
    title: str | None = None

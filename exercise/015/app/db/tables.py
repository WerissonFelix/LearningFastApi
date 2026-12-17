from sqlmodel import SQLModel, Field, Relationship

from typing import Annotated

class ProjectBase(SQLModel):
    name: str = Field(index=True, unique=True)
    description: str | None = None 
    
class Project(ProjectBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    tasks: list["Task"] = Relationship(back_populates='project', cascade_delete=True)
    
class ProjectPublic(ProjectBase):
    '''class for Projects outputs'''
    id: int
   
class ProjectCreate(ProjectBase):
    pass
    
class ProjectUpdate(SQLModel):
    name: str | None = None
    description: str | None = None
    
class TaskBase(SQLModel):
    project_id: int = Field(foreign_key="project.id")
    description: str | None = None
    completed: bool = False
    title: str

class Task(TaskBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    project: Project = Relationship(back_populates='tasks')
    
class TaskPublicProject(TaskBase):
    ''' Class for Projects outputs'''
    id: int
    
class ProjectPublicTask(ProjectBase):
    ''' 
    class when the system needs to return
    some project with its tasks
    '''
    id: int
    tasks: list["TaskPublicProject"] = []
    
class TaskPublic(TaskBase):
    ''' Class for tasks outputs'''
    id: int
    project: ProjectPublicTask
class TaskCreate(TaskBase):
    pass
    
class TaskUpdate(SQLModel):
    project_id: int | None = None 
    description: str | None = None
    completed: bool | None = None
    title: str | None = None

from fastapi import FastAPI, Depends
from db.database import create_db_and_tables
from routers import projects, tasks

app = FastAPI(
    dependencies=[Depends(create_db_and_tables, scope="lifespan")]
)

app.include_router(projects.router)
app.include_router(tasks.router)

@app.get('/')
async def root():
    return {'Hello': 'World'}
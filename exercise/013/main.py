from fastapi import FastAPI
from student_model import Student
from custom_exception import register_exception_handlers

app = FastAPI()

register_exception_handlers(app)

@app.post('/submission/')
async def create_submission(student: Student):
    return {'student': student}
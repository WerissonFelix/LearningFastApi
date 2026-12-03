from fastapi import FastAPI, Form, File, UploadFile, HTTPException
from pydantic import BaseModel, Field, EmailStr
from typing import Annotated

app = FastAPI()

class Student(BaseModel):
    name: str = Field(min_length=3, description="Student's full name")
    email: EmailStr = Field(description="Student's email")
        
@app.post("/submissions/")
async def create_submission(
    student_name: Annotated[str, Form(min_length=3, description="Student's full name")],
    student_email: Annotated[EmailStr, Form(description="Student's email")],
    description: Annotated[str, Form(description="Description of the submission", min_length=10)],
    document: Annotated[UploadFile, File(description='Uploaded document (PDF)')]
    
):
    student = Student(
        name=student_name, email=student_email)
    if document.content_type != "application/pdf":
        raise HTTPException(
            status_code=400, 
            detail="Invalid file type. Only PDF files are allowed"
        )
    
    return {
        "message": "Submission received successfully",
        "student": {
            "name": student.name,
            "email": student.email,
        },
        "document": {
            "filename": document.filename,
            "content_type": document.content_type
        },
        "submission_description": description
    }
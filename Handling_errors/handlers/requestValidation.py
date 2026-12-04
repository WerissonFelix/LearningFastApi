from pydantic import BaseModel
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

app = FastAPI()

class User(BaseModel):
    name: str 
    age: int
    
    
@app.exception_handler(RequestValidationError)
async def validation_exception_error(
    request: Request, 
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content={
            "error": "ValidationError",
            "message": "Invalid request data",
            "details": exc.errors()
        }
    )

@app.post("/users/")
def create_user(user: User):
    return user
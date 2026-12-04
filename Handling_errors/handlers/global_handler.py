from fastapi.responses import JSONResponse
from fastapi.requests import Request
from fastapi import FastAPI
import logging

app = FastAPI()
logger = logging.getLogger(__name__)

@app.exception_handler(Exception)
async def unexpected_exception_handler(
    request: Request,
    exc: Exception
):  
    logger.exception("Unexpected application error")
    
    return JSONResponse(
        status_code=500,
        content={
            "error": "InternalServerError",
            "message": "An unexpected error occurred."
        }
    )

''' 
@app.get("/calculate/")
async def calculate():
    result = function_that_does_not_exist()
    return result
'''
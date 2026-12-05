from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.requests import Request
from fastapi import FastAPI


def register_exception_handlers(app: FastAPI):
    @app.exception_handler(RequestValidationError)
    async def submission_error(request: Request, exce: RequestValidationError):
        return  JSONResponse(
        status_code=422,
        content={
            "error": "ValidationError",
            "message": "The submitted data is invalid.",
            "details": exce.errors()
        }
    )
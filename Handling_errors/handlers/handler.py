from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

@app.exception_handler(ZeroDivisionError)
async def division_error_handler(request: Request,exc: ZeroDivisionError):
    return JSONResponse(
        status_code=400,
        content={
            "error": "DivisionError",
            "message": "Division by zero is not allowed."
        }
    )

@app.get("/divide")
def divide():
    return 10 / 0
from fastapi.responses import JSONResponse

# based on Starlette


response = JSONResponse(
    status_code=400,
    content={
        "error": "InvalidInput",
        "message": "The provided data is invalid."
    }
)
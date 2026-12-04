from fastapi import FastAPI, HTTPException
from fastapi.requests import Request
from fastapi.responses import JSONResponse
import logging

app = FastAPI()

logger = logging.getLogger(__name__)

books = {1: 'book1', 2: 'book2', 3: 'book3'}

@app.exception_handler(Exception)
async def unexpected_hanlder(request: Request, exc: Exception):
    logger.exception("Unexpected application error")
    return JSONResponse(
        status_code=500,
        content={
            "error": "InternalServerError",
            "message": "An unexpected error occurred."
        }
    )
  
@app.get("/books/{book_id}")
async def get_book(book_id: int):
    book = books[book_id] if book_id in books else None

    if book is None:
        raise HTTPException(status_code=404, detail="book not found")  

    return book
from fastapi import FastAPI, File, Form, UploadFile
from typing import Annotated

app = FastAPI()

@app.post("/files/")
async def create_file(
    file: Annotated[bytes, File(description=" File A as bytes")],
    fileb: Annotated[UploadFile, File(description=" File B as UploadFile")],
    token: Annotated[str, Form()]
):
    return {
        "file_size": len(file),
        "token": token,
        "fileb_content_type": fileb.content_type,
    }
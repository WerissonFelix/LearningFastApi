from fastapi import FastAPI, File, UploadFile, Path
from typing import Annotated

app = FastAPI()


@app.post('/files/')
async def create_file(file: Annotated[bytes, File()]):
    return {'file_size': len(file)}

@app.post('/uploadfile/')
async def create_upload_file(file: UploadFile):
    return {"file_name": file.filename}

''' 

========= ADDITIONAL META DATA ========

'''
 
@app.post("/filesDescription/")        
async def create_file(
    file: Annotated[bytes, File(description="A file read as bytes")]
    ):
    return {"file_size": len(file)}

@app.post("/uploadfileDescription/")
async def create_upload_file(
    file: Annotated[UploadFile, File(description="A file read as UploadFile")]
    ):
    return {"file_name": len(file)}
        
    
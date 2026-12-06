from fastapi import FastAPI, Depends 
from typing import Annotated

app = FastAPI()

@app.get('/user/')
async def get_user():
    print("Getting user")
    return {"name": "John"}


def dependency_a(
    user: Annotated[dict, Depends(get_user)]
):
    return user


def dependency_b(
    user: Annotated[dict, Depends(get_user)]
):
    return user

'''
Here, buy default Fastapi will reuse the value returned by get_user
for dependency A and B
'''


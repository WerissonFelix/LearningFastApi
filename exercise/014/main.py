from fastapi import FastAPI, Query, HTTPException, Depends

from typing import Annotated

USERS = {
    "token123": {"username": "john", "role": "user"},
    "admin123": {"username": "admin", "role": "admin"}
}


def get_current_user(token: Annotated[str, Query()]):
    if token in USERS:
        return USERS[token]
    raise HTTPException(status_code=401, detail="Invalid tokens")

def get_admin_user(user: Annotated[dict, Depends(get_current_user)]):
    if user['role'] == 'admin':
        return user
    raise HTTPException(status_code=403, detail="The user isn't an administrator")

app = FastAPI()


@app.get('/profile/')
async def get_profile(user: Annotated[dict, Depends(get_current_user)]):
    return user

@app.get('/admin/dashboard/')
async def get_dashboard(user: Annotated[dict, Depends(get_admin_user)]):
    return user
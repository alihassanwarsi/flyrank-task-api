from supabase_client import supabase
from fastapi import Body, FastAPI, HTTPException, Response, Request, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from database import (
    create_postgres_database,
    create_task_in_database,
    delete_task_from_database,
    get_all_tasks,
    get_task_by_id,
    update_task_in_database,
)

class AuthRequest(BaseModel):
    email: str | None = None
    password: str | None = None

app = FastAPI(
    title="Task API",
    description="A simple API for managing tasks.",
    version="1.0"
)

create_postgres_database()

@app.post("/auth/signup", status_code=201)
def signup(data: AuthRequest):
    if not data.email or not data.password:
        return JSONResponse(status_code=400, content={"error": "Email and password are required"})

    try:
        response = supabase.auth.sign_up({"email": data.email, "password": data.password})

        return {"user": jsonable_encoder(response.user)}

    except Exception:
        return JSONResponse(status_code=400, content={"error": "Failed to sign up user"})

@app.post("/auth/login")
def login(data: AuthRequest):
    if not data.email or not data.password:
        return JSONResponse(status_code=400, content={"error": "Email and password are required"})

    try:
        response = supabase.auth.sign_in_with_password({"email": data.email, "password": data.password})

        if response.session is None:
            return JSONResponse(status_code=401, content={"error": "Invalid login credentials"})

        return {"access_token": response.session.access_token, "refresh_token": response.session.refresh_token}

    except Exception:
        return JSONResponse(status_code=401, content={"error": "Invalid login credentials"})

@app.get("/public/info")
def public_info():
    return {"message": "Welcome stranger! This info is public."}

def get_current_user(request: Request):
    authorization = request.headers.get("Authorization")

    if not authorization:
        raise HTTPException(status_code=401, detail="Access token required")

    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Access token required")

    token = authorization.replace("Bearer ", "", 1).strip()

    if not token:
        raise HTTPException(status_code=401, detail="Access token required")

    try:
        response = supabase.auth.get_user(token)
        return response.user

    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    
@app.get("/protected/profile")
def protected_profile(user = Depends(get_current_user)):
    return {
        "id": user.id,
        "email": user.email,
        "created_at": user.created_at
    }

@app.get("/protected/dashboard")
def protected_dashboard(user = Depends(get_current_user)):
    return {
        "message": "Welcome to your dashboard",
        "email": user.email
    }

@app.post("/auth/logout", status_code=204)
def logout(user = Depends(get_current_user)):
    try:
        supabase.auth.sign_out()
        return Response(status_code=204)

    except Exception:
        return JSONResponse(status_code=400,  content={"error": "Unable to log out"})
    
@app.get("/", summary="Show API information")
def api_info():
    return{
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }

@app.get("/health", summary="Check API health")
def check_health():
    return {"status": "ok"}


@app.get("/tasks", summary="Get all tasks")
def get_tasks():
    return get_all_tasks()

@app.get("/tasks/{task_id}", summary="Get one task")
def get_task(task_id: int):
    task = get_task_by_id(task_id,)
    if task is None:
        return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})
    return task

@app.post("/tasks", status_code=201, summary="Create a task")
def create_task(task_data: dict = Body(default=None)):

    if task_data is None:
        return JSONResponse(status_code=400, content={"error": "Task information is required"})

    title = task_data.get("title")

    if not isinstance(title, str) or title.strip() == "":
        return JSONResponse(status_code=400, content={"error": "Invalid task title"})

    return create_task_in_database(title.strip())

@app.put("/tasks/{task_id}", summary="Update a task")
def update_task(task_id: int, task_data: dict = Body(default=None)):
    existing_task = get_task_by_id(task_id)

    if existing_task is None:
        return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})

    if not task_data:
        return JSONResponse(status_code=400,content={"error": "No data provided for update"})

    if "title" not in task_data and "done" not in task_data:
        return JSONResponse(status_code=400, content={"error": "No valid fields provided for update"})

    new_title = existing_task["title"]
    new_done = existing_task["done"]

    if "title" in task_data:
        title = task_data["title"]

        if not isinstance(title, str) or title.strip() == "":
            return JSONResponse(status_code=400, content={"error": "Invalid task title"})

        new_title = title.strip()

    if "done" in task_data:
        done = task_data["done"]

        if not isinstance(done, bool):
            return JSONResponse(status_code=400, content={"error": "Done must be true or false"})

        new_done = done

    return update_task_in_database(task_id, new_title, new_done)

@app.delete("/tasks/{task_id}", status_code=204, summary="Delete a task")
def delete_task(task_id: int):
    deleted = delete_task_from_database(task_id)

    if not deleted:
        return JSONResponse(
            status_code=404,
            content={"error": f"Task {task_id} not found"}
        )

    return Response(status_code=204)
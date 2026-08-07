from supabase_client import supabase
from fastapi import Body, FastAPI, Response
from fastapi.responses import JSONResponse
from database import (
    create_postgres_database,
    create_task_in_database,
    delete_task_from_database,
    get_all_tasks,
    get_task_by_id,
    update_task_in_database,
)

app = FastAPI(
    title="Task API",
    description="A simple API for managing tasks.",
    version="1.0"
)

create_postgres_database()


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
from typing import Any

from fastapi import Body, FastAPI, Response
from fastapi.responses import JSONResponse

app = FastAPI()

tasks = [
    {"id": 1, "title": "Complete internship assignment", "done": False},
    {"id": 2, "title": "Review FastAPI concepts", "done": True},
    {"id": 3, "title": "Update GitHub repository", "done": False},
]

@app.get("/")
def api_info():
    return{
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }

@app.get("/health")
def check_health():
    return {"status": "ok"}


@app.get("/tasks")
def get_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})

@app.post("/tasks", status_code=201)
def create_task(task_data: dict = Body(default=None)):
    title = task_data.get("title")

    if not isinstance(title, str) or title.strip() == "":
        return JSONResponse(status_code=400, content={"error": "Invalid task title"})

    new_task = {
        "id": len(tasks) + 1,
        "title": title,
        "done": False
    }

    tasks.append(new_task)
    return new_task

@app.put("/tasks/{task_id}")
def update_task(task_id: int, task_data: dict = Body(default=None)):
    task_to_update = None

    for task in tasks:
        if task["id"] == task_id:
            task_to_update = task
            break

    if task_to_update is None:
        return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})

    if not task_data:
        return JSONResponse(status_code=400, content={"error": "No data provided for update"})

    if "title" not in task_data and "done" not in task_data:
        return JSONResponse(status_code=400, content={"error": "No valid fields provided for update"})

    if "title" in task_data:
        title = task_data["title"]
        if not isinstance(title, str) or title.strip() == "":
            return JSONResponse(status_code=400, content={"error": "Invalid task title"})
        task_to_update["title"] = title.strip()

    if "done" in task_data:
        done = task_data["done"]
        if not isinstance(done, bool):
            return JSONResponse(status_code=400, content={"error": "Invalid task done status"})
        
        task_to_update["done"] = done

    return task_to_update

@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return Response(status_code=204)

    return JSONResponse(
        status_code=404,
        content={"error": f"Task {task_id} not found"}
    )
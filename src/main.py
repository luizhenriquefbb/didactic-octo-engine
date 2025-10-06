import datetime
from fastapi import FastAPI
from databases import Database

app = FastAPI()


# ===========


async def get_database_connection():
    database = Database("sqlite+aiosqlite:///src/db/example.db")
    await database.connect()

    return database


@app.get("/projects/")
async def get_project():
    database = await get_database_connection()

    query = "SELECT id, name, description, created_at FROM Projects"
    rows = await database.fetch_all(query=query)

    return rows


@app.get("/projects/{project_id}")
async def get_project_by_id(project_id: int):
    raise NotImplementedError()


@app.get("/projects/{project_id}")
async def delete_project(project_id: int):
    raise NotImplementedError()


@app.put("/projects/{project_id}")
async def update_project(project_it: int):
    raise NotImplementedError()


@app.post("/projects/")
async def create_project():
    database = await get_database_connection()

    query = "INSERT INTO Projects (name, description, created_at) VALUES (:name, :description, :created_at)"

    now = datetime.datetime.now()

    # TODO: get from the body
    values = [
        {"name": "Daisy", "description": "Some description 1", "created_at": now},
        {"name": "Neil", "description": "Some description 2", "created_at": now},
        {"name": "Carol", "description": "Some description 2", "created_at": now},
    ]
    await database.execute_many(query=query, values=values)

    return {}


# ===============


@app.post("/projects/{project_id}/tasks/")
async def create_task(project_it: int):
    raise NotImplementedError()


@app.get("/projects/{project_id}/tasks/")
async def get_tasks_by_project(project_it: int):
    raise NotImplementedError()


@app.put("/tasks/{task_id}")
async def update_task_by_task_id(project_it: int):
    raise NotImplementedError()


@app.delete("/tasks/{task_id}")
async def delete_task_by_task_id(project_it: int):
    raise NotImplementedError()

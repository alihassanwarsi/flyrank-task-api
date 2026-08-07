import os
import sqlite3
import psycopg
from dotenv import load_dotenv

load_dotenv(override=True)

def get_connection():
    connection = sqlite3.connect("tasks.db")
    connection.row_factory = sqlite3.Row
    return connection

def create_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done INTEGER NOT NULL
        )
    ''')

    cursor.execute("SELECT COUNT(*) FROM tasks")
    task_count = cursor.fetchone()[0]

    if task_count == 0:
        example_tasks = [
            ("Complete internship assignment", 0),
            ("Review FastAPI concepts", 1),
            ("Update GitHub repository", 0)
        ]

        cursor.executemany("INSERT INTO tasks (title, done) VALUES (?, ?)", example_tasks)

    connection.commit()
    connection.close()

def get_all_tasks():
    connection = get_postgres_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tasks ORDER BY id")
    rows = cursor.fetchall()
    connection.close()

    tasks = []

    for row in rows:
        tasks.append({
            "id": row[0],
            "title": row[1],
            "done": bool(row[2])
        })

    return tasks

def get_task_by_id(task_id):
    connection = get_postgres_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tasks WHERE id = %s", (task_id,))

    row = cursor.fetchone()
    connection.close()

    if row is None:
        return None

    return {
        "id": row[0],
        "title": row[1],
        "done": bool(row[2])
    }

def create_task_in_database(title):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("INSERT INTO tasks (title, done) VALUES (?, ?)", (title, 0))

    connection.commit()

    new_task_id = cursor.lastrowid

    connection.close()

    return {
        "id": new_task_id,
        "title": title,
        "done": False
    }

def update_task_in_database(task_id, title, done):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("UPDATE tasks SET title = ?, done = ? WHERE id = ?", (title, int(done), task_id))

    connection.commit()
    connection.close()

    return get_task_by_id(task_id)

def delete_task_from_database(task_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    deleted = cursor.rowcount

    connection.commit()
    connection.close()

    return deleted > 0

def get_postgres_connection():
    database_url = os.getenv("DATABASE_URL")

    if database_url is None:
        raise ValueError("DATABASE_URL is missing from .env")

    return psycopg.connect(database_url)

def create_postgres_database():
    connection = get_postgres_connection()
    cursor = connection.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks(
            id SERIAL PRIMARY KEY,
            title TEXT NOT NULL,
            done BOOLEAN NOT NULL DEFAULT FALSE
        )
    ''')

    cursor.execute("SELECT COUNT(*) FROM tasks")
    task_count = cursor.fetchone()[0]

    if task_count == 0:
        example_tasks = [
            ("Complete internship assignment", False),
            ("Review FastAPI concepts", True),
            ("Update GitHub repository", False)
        ]

        cursor.executemany("INSERT INTO tasks (title, done) VALUES (%s, %s)", example_tasks)

    connection.commit()
    connection.close()
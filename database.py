import sqlite3

def get_connection():
    return sqlite3.connect("tasks.db")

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

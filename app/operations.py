from app.db import get_connection


def add_task(task):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO todos (task) VALUES (%s)",
                (task,)
            )
        conn.commit()


def get_all_tasks():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM todos")
            return cur.fetchall()


def get_incomplete_tasks():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT * FROM todos WHERE completed = FALSE"
            )
            return cur.fetchall()


def update_task(task_id, status):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE todos SET completed = %s WHERE id = %s",
                (status, task_id)
            )
        conn.commit()


def delete_task(task_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM todos WHERE id = %s",
                (task_id,)
            )
        conn.commit()
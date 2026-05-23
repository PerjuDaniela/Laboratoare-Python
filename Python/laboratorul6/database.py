import sqlite3


DATABASE_NAME = "tasks.db"


# Crearea bazei de date
def init_db():

    with sqlite3.connect(DATABASE_NAME) as connection:

        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                priority TEXT NOT NULL,
                completed INTEGER DEFAULT 0,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()


# Adăugarea unei sarcini
def add_task(task):

    with sqlite3.connect(DATABASE_NAME) as connection:

        connection.row_factory = sqlite3.Row

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO tasks
            (title, description, priority, completed)
            VALUES (?, ?, ?, ?)
        """, (
            task.title,
            task.description,
            task.priority,
            int(task.completed)
        ))

        connection.commit()

        task_id = cursor.lastrowid

        return get_task_by_id(task_id)


# Obținerea tuturor sarcinilor
def get_all_tasks(completed=None):

    with sqlite3.connect(DATABASE_NAME) as connection:

        connection.row_factory = sqlite3.Row

        cursor = connection.cursor()

        if completed is None:

            cursor.execute("SELECT * FROM tasks")

        else:

            cursor.execute("""
                SELECT * FROM tasks
                WHERE completed = ?
            """, (int(completed),))

        tasks = cursor.fetchall()

        return [dict(task) for task in tasks]


# Obținerea unei sarcini după ID
def get_task_by_id(task_id):

    with sqlite3.connect(DATABASE_NAME) as connection:

        connection.row_factory = sqlite3.Row

        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM tasks
            WHERE id = ?
        """, (task_id,))

        task = cursor.fetchone()

        if task:
            return dict(task)

        return None


# Actualizarea sarcinii
def update_task(task_id, task):

    with sqlite3.connect(DATABASE_NAME) as connection:

        cursor = connection.cursor()

        cursor.execute("""
            UPDATE tasks
            SET title = ?,
                description = ?,
                priority = ?,
                completed = ?
            WHERE id = ?
        """, (
            task.title,
            task.description,
            task.priority,
            int(task.completed),
            task_id
        ))

        connection.commit()

        return get_task_by_id(task_id)


# Marcarea sarcinii ca finalizată
def complete_task(task_id):

    with sqlite3.connect(DATABASE_NAME) as connection:

        cursor = connection.cursor()

        cursor.execute("""
            UPDATE tasks
            SET completed = 1
            WHERE id = ?
        """, (task_id,))

        connection.commit()

        return get_task_by_id(task_id)


# Ștergerea sarcinii
def delete_task(task_id):

    with sqlite3.connect(DATABASE_NAME) as connection:

        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM tasks
            WHERE id = ?
        """, (task_id,))

        connection.commit()


# Căutarea sarcinilor
def search_tasks(keyword=None, priority=None):

    with sqlite3.connect(DATABASE_NAME) as connection:

        connection.row_factory = sqlite3.Row

        cursor = connection.cursor()

        query = "SELECT * FROM tasks WHERE 1=1"

        parameters = []

        if keyword:

            query += """
                AND (
                    title LIKE ?
                    OR description LIKE ?
                )
            """

            parameters.append(f"%{keyword}%")
            parameters.append(f"%{keyword}%")

        if priority:

            query += " AND priority = ?"

            parameters.append(priority)

        cursor.execute(query, parameters)

        tasks = cursor.fetchall()

        return [dict(task) for task in tasks]


# Statistici
def get_statistics():

    with sqlite3.connect(DATABASE_NAME) as connection:

        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM tasks")
        total = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*) FROM tasks
            WHERE completed = 1
        """)
        completed = cursor.fetchone()[0]

        pending = total - completed

        cursor.execute("""
            SELECT priority, COUNT(*)
            FROM tasks
            GROUP BY priority
        """)

        priorities = {
            "high": 0,
            "medium": 0,
            "low": 0
        }

        for row in cursor.fetchall():

            priorities[row[0]] = row[1]

        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "by_priority": priorities
        }
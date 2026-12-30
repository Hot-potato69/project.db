import sqlite3

conn = sqlite3.connect('student.db')
cursor = conn.cursor()
cursor.execute(
    """Create table users(
        id INTEGER PRIMARY KEY,
        name text
        )
        """
)
conn.commit()
conn.close()

import sqlite3

DATABASE_NAME = "carbonil_pasumai.db"


def connect_db():
    return sqlite3.connect(DATABASE_NAME)


def create_tables():

    conn = connect_db()
    cursor = conn.cursor()

    # Blue Carbon Projects Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_name TEXT NOT NULL,
            location TEXT NOT NULL,
            ecosystem TEXT NOT NULL,
            area REAL NOT NULL
        )
    """)

    # Organizations Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS organizations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            organization_name TEXT NOT NULL,
            email TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_project(name, location, ecosystem, area):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO projects
        (project_name, location, ecosystem, area)
        VALUES (?, ?, ?, ?)
    """, (name, location, ecosystem, area))

    conn.commit()
    conn.close()


def get_projects():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM projects")

    projects = cursor.fetchall()

    conn.close()

    return projects


def get_project_count():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM projects")

    count = cursor.fetchone()[0]

    conn.close()

    return count

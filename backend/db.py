import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT")
}


def get_connection():
    """
    Create PostgreSQL connection.
    """
    return psycopg2.connect(**DB_CONFIG)


def execute_query(sql_query):
    """
    Execute SQL query and return results.
    """
    conn = get_connection()

    try:
        cursor = conn.cursor(cursor_factory=RealDictCursor)

        cursor.execute(sql_query)

        rows = cursor.fetchall()

        conn.commit()

        return rows

    finally:
        cursor.close()
        conn.close()


def get_schema():
    """
    Returns complete database schema.
    Example:
    {
        "customers":["id","name","email"],
        "orders":["id","customer_id","amount"]
    }
    """

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT table_name,column_name
        FROM information_schema.columns
        WHERE table_schema='public'
        ORDER BY table_name,column_name;
    """)

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    schema = {}

    for table,column in rows:

        if table not in schema:
            schema[table]=[]

        schema[table].append(column)

    return schema
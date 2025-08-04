
import os
import psycopg2

def get_connection():
    db_url = os.getenv("DATABASE_URL") or "dbname=gimnasio user=postgres password=postgres host=localhost"
    return psycopg2.connect(db_url)

import os
import psycopg2
from fastapi import FastAPI

app = FastAPI()

DB_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/postgres")


@app.get("/")
def read_root():
    return {"message": "Hello, World!"}


@app.get("/add/{a}/{b}")
def add_numbers(a: int, b: int):
    return {"result": a + b}


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/db-check")
def db_check():
    conn = psycopg2.connect(DB_URL)
    cur = conn.cursor()
    cur.execute("SELECT 1;")
    result = cur.fetchone()
    cur.close()
    conn.close()
    return {"db_result": result[0]}
from fastapi import FastAPI
import sqlite3

app = FastAPI()

def get_db_connection():
    conn = sqlite3.connect("SQLite.db", check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/")
def root():
    return {"message": "Weather API is running"}

@app.get("/weather")
def get_weather():
    conn = get_db_connection()
    data = conn.execute(
        "SELECT * FROM weather_classification_data LIMIT 20"
    ).fetchall()
    conn.close()
    return [dict(row) for row in data]

@app.get("/summary")
def summary():
    conn = get_db_connection()
    data = conn.execute("""
        SELECT weather,
               COUNT(*) AS total,
               ROUND(AVG(temperature),2) AS avg_temp
        FROM weather_classification_data
        GROUP BY weather
    """).fetchall()
    conn.close()
    return [dict(row) for row in data]

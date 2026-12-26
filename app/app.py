import os

import psycopg
from flask import Flask, jsonify

app = Flask(__name__)


def get_db_connection():
    return psycopg.connect(
        host=os.environ["POSTGRES_HOST"],
        port=os.environ["POSTGRES_PORT"],
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    )


@app.get("/")
def index():
    return """
    <!doctype html>
    <html lang="uk">
      <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>ЛР №3 — Docker Compose</title>
      </head>
      <body>
        <h1>Вебзастосунок працює в Docker</h1>
        <p>Сторінка доступна через Docker Compose.</p>
        <a href="/api/status">Переглянути API</a>
      </body>
    </html>
    """


@app.get("/api/status")
def status():
    return jsonify(status="ok", message="Flask app is running")


@app.get("/announcements")
def announcements():
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id, title, body, created_at FROM announcements "
                "ORDER BY created_at DESC"
            )
            rows = cursor.fetchall()

    data = [
        {
            "id": row[0],
            "title": row[1],
            "body": row[2],
            "created_at": row[3].isoformat(),
        }
        for row in rows
    ]
    return jsonify(data)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ["APP_PORT"]))

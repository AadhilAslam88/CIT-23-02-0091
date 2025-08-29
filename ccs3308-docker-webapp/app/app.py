import os
import time
from flask import Flask, request, jsonify
import psycopg2
from psycopg2.extras import RealDictCursor

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_USER = os.getenv("DB_USER", "appuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "apppass")
DB_NAME = os.getenv("DB_NAME", "appdb")

app = Flask(__name__)

def get_conn():
    return psycopg2.connect(
        host=DB_HOST, port=DB_PORT, user=DB_USER,
        password=DB_PASSWORD, dbname=DB_NAME
    )

def init_db():
    # Wait for DB to be ready (extra safety even with healthcheck)
    for _ in range(20):
        try:
            with get_conn() as conn, conn.cursor() as cur:
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS visits (
                        id SERIAL PRIMARY KEY,
                        seen_at TIMESTAMP DEFAULT NOW()
                    );
                """)
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS items (
                        id SERIAL PRIMARY KEY,
                        text VARCHAR(255) NOT NULL,
                        created_at TIMESTAMP DEFAULT NOW()
                    );
                """)
                conn.commit()
                return
        except Exception as e:
            time.sleep(1)
    raise RuntimeError("Database not reachable")

@app.route("/health")
def health():
    try:
        with get_conn() as conn, conn.cursor() as cur:
            cur.execute("SELECT 1;")
        return "ok", 200
    except Exception as e:
        return str(e), 500

@app.route("/")
def index():
    # increment visits
    with get_conn() as conn, conn.cursor(cursor_factory=RealDictCursor) as cur:
        cur.execute("INSERT INTO visits DEFAULT VALUES RETURNING id, seen_at;")
        conn.commit()
        cur.execute("SELECT COUNT(*) AS count FROM visits;")
        count = cur.fetchone()["count"]
    return f"Hello, CCS3308! You've visited this page {count} times.\n"

@app.route("/items", methods=["GET", "POST"])
def items():
    if request.method == "POST":
        text = request.json.get("text") if request.is_json else request.form.get("text")
        if not text:
            return jsonify({"error": "text is required"}), 400
        with get_conn() as conn, conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("INSERT INTO items (text) VALUES (%s) RETURNING id, text, created_at;", (text,))
            row = cur.fetchone()
            conn.commit()
            return jsonify(row), 201
    else:
        with get_conn() as conn, conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT id, text, created_at FROM items ORDER BY id DESC;")
            rows = cur.fetchall()
            return jsonify(rows), 200

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)

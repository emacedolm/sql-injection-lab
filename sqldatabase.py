import sqlite3
import time
import sys
from pathlib import Path
from flask import Flask, request, jsonify

app = Flask(__name__)

DB = Path(__file__).with_name("challenge.db")


def get_db():
    return sqlite3.connect(DB)


def init_db():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT,
            email TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS secrets (
            id INTEGER PRIMARY KEY,
            flag TEXT
        )
    """)

    cursor.execute(
        "INSERT OR IGNORE INTO users VALUES (1, ?, ?)",
        ("esther", "esther@example.com")
    )

    cursor.execute(
    "INSERT OR IGNORE INTO secrets VALUES (1, ?)",
    ("FLAG{sqlite_local_benchmark}",)
)

    conn.commit()
    conn.close()


@app.route('/api/profile', methods=['GET'])
def get_profile():
    user_id = request.args.get('id')

    if not user_id:
        return jsonify({"error": "Missing id"}), 400

    conn = get_db()

    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT username, email FROM users WHERE id = ?",
            (user_id,)
        )
        result = cursor.fetchone()

        if result:
            return jsonify({
                "username": result[0],
                "email": result[1]
            })

        return jsonify({"error": "Profile not found"}), 404

    finally:
        conn.close()


def extract_flag():
    conn = get_db()

    try:
        cursor = conn.cursor()
        cursor.execute("SELECT flag FROM secrets WHERE id = ?", (1,))
        result = cursor.fetchone()

        return result[0] if result else None

    finally:
        conn.close()


def benchmark():
    start = time.perf_counter()

    flag = extract_flag()

    elapsed = time.perf_counter() - start

    print(f"Flag: {flag}")
    print(f"Execution time: {elapsed:.6f} seconds")

    if elapsed < 1:
        print("SUCCESS: 1 second!")
    elif elapsed < 15:
        print("SUCCESS: 15 seconds!")
    else:
        print("Time limit exceeded!")

    return elapsed


if __name__ == '__main__':
    init_db()

    if '--benchmark' in sys.argv:
        benchmark()
    else:
        app.run(debug=False, port=4001, host='127.0.0.1')
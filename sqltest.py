from flask import Flask, request, jsonify, send_file
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('challenge.db')
    return conn

@app.route('/api/user', methods=['GET'])
def get_user():
    username = request.args.get('username', '')

    conn = get_db()
    cursor = conn.cursor()

    query = "SELECT username, email FROM users WHERE username = ?"
    try:
        cursor.execute(query, (username,))
        result = cursor.fetchone()
        if result:
            return jsonify({"username": result[0], "email": result[1]})
        return jsonify({"error": "User not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

@app.route('/api/profile', methods=['GET'])
def get_profile():
    user_id = request.args.get('id')

    if not user_id:
        return jsonify({"error": "Missing id parameter"}), 400

    conn = get_db()
    cursor = conn.cursor()

    query = "SELECT username, email FROM users WHERE id = ?"

    try:
        cursor.execute(query, (user_id,))
        result = cursor.fetchone()

        if result:
            return jsonify({"username": result[0], "email": result[1]})

        return jsonify({"error": "Profile not found"}), 404

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    finally:
        conn.close()

if __name__ == '__main__':
    app.run(debug=True, port=4001, host='0.0.0.0')
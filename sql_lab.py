import sqlite3

conn = sqlite3.connect("sql_lab.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    email TEXT
)
""")

usuarios = [
    ("Esther", "emacedo.lm@gmail.com"),
    ("Lisan al-gaib", "vejamduna@emdezembro.com"),
    ("Roger", "Roger@outlook.com"),
    ("Muad'Dib", "Muad@Dib.com")
]

cursor.executemany(
    "INSERT OR IGNORE INTO users (username, email) VALUES (?, ?)",
    usuarios
)

conn.commit()

print("\n==USERS==")

cursor.execute("SELECT * FROM users")
for usuario in cursor.fetchall():
    print(usuario)

username = input("\nUsername: ")

print("\n=== TEST F-STRING ===")

query_vulnerable = f"""
SELECT id, username, email
FROM users
WHERE username = '{username}'
"""

print("SQL executado:")
print(query_vulnerable)

cursor.execute(query_vulnerable)
print("Result:", cursor.fetchall())

print("\n=== PARAMETER TEST ===")

query_safe = """
SELECT id, username, email
FROM users
WHERE username = ?
"""

print("SQL executado:")
print(query_safe)

cursor.execute(query_safe, (username,))
print("Resultado:", cursor.fetchall())

conn.close()
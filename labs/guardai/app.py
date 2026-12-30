"""GuardAI: login corrigido, exclusivamente em SQLite local com dados fictícios."""
import sqlite3


def create_lab_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (username TEXT PRIMARY KEY, password TEXT NOT NULL)")
    # Texto puro apenas para isolar a demonstração de SQLi; não usar em produção.
    conn.executemany("INSERT INTO users VALUES (?, ?)", [
        ("alice", "demo-only"), ("d'angelo", "demo-only-2")
    ])
    return conn


def login(conn, username, password):
    row = conn.execute(
        "SELECT 1 FROM users WHERE username = ? AND password = ?",
        (username, password),
    ).fetchone()
    return row is not None


if __name__ == "__main__":
    with create_lab_db() as db:
        print("Login fictício válido:", login(db, "alice", "demo-only"))
        print("Login fictício inválido:", login(db, "alice", "incorrect"))

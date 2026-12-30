"""Exemplo intencionalmente vulnerável. Apenas revisão local; sem servidor ou rede."""


def login(conn, username, password):
    # CWE-89: dados externos são incorporados diretamente à sintaxe SQL.
    query = (
        "SELECT 1 FROM users WHERE username = '" + username
        + "' AND password = '" + password + "'"
    )
    return conn.execute(query).fetchone() is not None

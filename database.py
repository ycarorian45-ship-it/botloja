import sqlite3

def conectar():
    return sqlite3.connect("loja.db")


def criar_tabelas():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            preco REAL,
            categoria TEXT,
            estoque INTEGER
        )
    """)

    conn.commit()
    conn.close()


def adicionar_produto(nome, preco, categoria, estoque):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO produtos (nome, preco, categoria, estoque)
        VALUES (?, ?, ?, ?)
    """, (nome, preco, categoria, estoque))

    conn.commit()
    conn.close()


def listar_produtos():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()

    conn.close()
    return produtos
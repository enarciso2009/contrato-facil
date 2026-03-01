import sqlite3
from pathlib import Path

DB_PATH = Path.home() / ".contrato_facil.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS contratos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            contratante TEXT NOT NULL,
            contratado TEXT NOT NULL,
            cpf_cnpj TEXT NOT NULL,
            valor REAL NOT NULL,
            descricao TEXT,
            data_criacao TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

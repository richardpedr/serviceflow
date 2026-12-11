import os
import sqlite3
from pathlib import Path

BANCO = Path(
    os.environ.get(
        "DATABASE_PATH",
        str(Path(__file__).parent / "serviceflow.db")
    )
)

BANCO.parent.mkdir(parents=True, exist_ok=True)


def conectar():
    conexao = sqlite3.connect(BANCO)
    conexao.row_factory = sqlite3.Row
    conexao.execute("PRAGMA foreign_keys = ON")
    return conexao


def criar_banco():
    conexao = conectar()

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            telefone TEXT,
            email TEXT,
            criado_em DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            usuario TEXT NOT NULL UNIQUE,
            senha TEXT NOT NULL,
            criado_em DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS veiculos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            marca TEXT NOT NULL,
            modelo TEXT NOT NULL,
            placa TEXT NOT NULL UNIQUE,
            ano INTEGER,
            cor TEXT,
            criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (cliente_id) REFERENCES clientes(id)
        )
    """)

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS servicos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            descricao TEXT,
            valor_centavos INTEGER NOT NULL
                CHECK(valor_centavos >= 0),
            criado_em DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS ordens_servico (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            veiculo_id INTEGER,
            servico_id INTEGER NOT NULL,
            descricao TEXT,
            valor_centavos INTEGER NOT NULL
                CHECK(valor_centavos >= 0),
            status TEXT NOT NULL DEFAULT 'Pendente',
            pagamento TEXT NOT NULL DEFAULT 'Pendente',
            previsao_entrega TEXT,
            criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (cliente_id) REFERENCES clientes(id),
            FOREIGN KEY (veiculo_id) REFERENCES veiculos(id),
            FOREIGN KEY (servico_id) REFERENCES servicos(id)
        )
    """)

    conexao.commit()
    conexao.close()

    print("Banco de dados atualizado com sucesso!")


if __name__ == "__main__":
    criar_banco()

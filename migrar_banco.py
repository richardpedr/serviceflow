
from banco import conectar

conexao = conectar()

try:
    colunas = conexao.execute(
        "PRAGMA table_info(ordens_servico)"
    ).fetchall()

    if any(c["name"] == "codigo_acesso" for c in colunas):

        conexao.execute("BEGIN IMMEDIATE")

        total_antes = conexao.execute(
            "SELECT COUNT(*) FROM ordens_servico"
        ).fetchone()[0]

        conexao.execute("""
            CREATE TABLE ordens_nova (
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

        conexao.execute("""
            INSERT INTO ordens_nova (
                id, cliente_id, veiculo_id, servico_id,
                descricao, valor_centavos, status,
                pagamento, previsao_entrega, criado_em
            )
            SELECT
                id, cliente_id, veiculo_id, servico_id,
                descricao, valor_centavos, status,
                pagamento, previsao_entrega, criado_em
            FROM ordens_servico
        """)

        total_depois = conexao.execute(
            "SELECT COUNT(*) FROM ordens_nova"
        ).fetchone()[0]

        if total_antes != total_depois:
            raise RuntimeError("Quantidade de ordens divergente.")

        conexao.execute("DROP TABLE ordens_servico")

        conexao.execute("""
            ALTER TABLE ordens_nova
            RENAME TO ordens_servico
        """)

        if conexao.execute("PRAGMA foreign_key_check").fetchall():
            raise RuntimeError("Erro nas referencias do banco.")

        conexao.commit()

        print("Migracao concluida com sucesso!")
        print(f"Ordens antes: {total_antes}")
        print(f"Ordens depois: {total_depois}")
        print("Coluna codigo_acesso removida.")

    else:
        print("O banco ja foi atualizado.")

except Exception as erro:
    conexao.rollback()
    print(f"Erro na migracao: {erro}")

finally:
    conexao.close()

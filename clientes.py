
import sqlite3
from flask import Blueprint, request, session, redirect, url_for
from flask import render_template
from banco import conectar

bp = Blueprint("clientes", __name__)


@bp.route("/clientes", methods=["GET", "POST"])
def listar():
    if "usuario_id" not in session:
        return redirect(url_for("login"))

    conexao = conectar()
    erro = request.args.get("erro", "")

    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        telefone = request.form.get("telefone", "").strip()
        email = request.form.get("email", "").strip()

        if not nome:
            erro = "Informe o nome do cliente."

        else:
            conexao.execute("""
                INSERT INTO clientes (nome, telefone, email)
                VALUES (?, ?, ?)
            """, (nome, telefone, email))

            conexao.commit()
            conexao.close()

            return redirect(url_for("clientes.listar"))

    clientes = conexao.execute("""
        SELECT * FROM clientes ORDER BY nome
    """).fetchall()

    conexao.close()

    return render_template(
        "clientes.html",
        clientes=clientes,
        erro=erro
    )


@bp.route("/clientes/<int:id>/editar", methods=["GET", "POST"])
def editar(id):
    if "usuario_id" not in session:
        return redirect(url_for("login"))

    conexao = conectar()
    erro = ""

    cliente = conexao.execute("""
        SELECT * FROM clientes WHERE id = ?
    """, (id,)).fetchone()

    if not cliente:
        conexao.close()
        return "Cliente não encontrado.", 404

    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        telefone = request.form.get("telefone", "").strip()
        email = request.form.get("email", "").strip()

        if not nome:
            erro = "Informe o nome do cliente."

        else:
            conexao.execute("""
                UPDATE clientes
                SET nome = ?, telefone = ?, email = ?
                WHERE id = ?
            """, (nome, telefone, email, id))

            conexao.commit()
            conexao.close()

            return redirect(url_for("clientes.listar"))

    conexao.close()

    return render_template(
        "editar_cliente.html",
        cliente=cliente,
        erro=erro
    )


@bp.route("/clientes/<int:id>/excluir", methods=["POST"])
def excluir(id):
    if "usuario_id" not in session:
        return redirect(url_for("login"))

    conexao = conectar()

    try:
        conexao.execute("""
            DELETE FROM clientes WHERE id = ?
        """, (id,))

        conexao.commit()

    except sqlite3.IntegrityError:
        conexao.rollback()

        return redirect(url_for(
            "clientes.listar",
            erro="Não é possível excluir um cliente vinculado a veículos ou ordens de serviço."
        ))

    finally:
        conexao.close()

    return redirect(url_for("clientes.listar"))




@bp.route("/clientes/<int:id>/historico")
def historico(id):
    if "usuario_id" not in session:
        return redirect(url_for("login"))

    conexao = conectar()

    try:
        cliente = conexao.execute("""
            SELECT * FROM clientes
            WHERE id = ?
        """, (id,)).fetchone()

        if not cliente:
            return "Cliente não encontrado.", 404

        veiculos = conexao.execute("""
            SELECT * FROM veiculos
            WHERE cliente_id = ?
            ORDER BY modelo
        """, (id,)).fetchall()

        ordens = conexao.execute("""
            SELECT
                o.*,
                s.nome AS servico,
                v.marca AS marca,
                v.modelo AS modelo,
                v.placa AS placa
            FROM ordens_servico o
            JOIN servicos s ON s.id = o.servico_id
            LEFT JOIN veiculos v ON v.id = o.veiculo_id
            WHERE o.cliente_id = ?
            ORDER BY o.id DESC
        """, (id,)).fetchall()

        total_pago = sum(
            o["valor_centavos"]
            for o in ordens
            if o["pagamento"] == "Pago"
            and o["status"] != "Cancelado"
        )

        total_pendente = sum(
            o["valor_centavos"]
            for o in ordens
            if o["pagamento"] == "Pendente"
            and o["status"] != "Cancelado"
        )

    finally:
        conexao.close()

    return render_template(
        "historico_cliente.html",
        cliente=cliente,
        veiculos=veiculos,
        ordens=ordens,
        total_pago=total_pago,
        total_pendente=total_pendente
    )


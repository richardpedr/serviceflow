
import sqlite3
from flask import Blueprint, request, session, redirect, url_for
from flask import render_template
from decimal import Decimal, DecimalException
from banco import conectar

bp = Blueprint("servicos", __name__)


def converter_valor(texto):
    valor = Decimal(texto.replace(",", "."))

    if not valor.is_finite() or valor < 0:
        raise ValueError()

    centavos = valor * 100

    if centavos != centavos.to_integral_value():
        raise ValueError()

    if centavos > 999999999:
        raise ValueError()

    return int(centavos)


@bp.route("/servicos", methods=["GET", "POST"])
def listar():
    if "usuario_id" not in session:
        return redirect(url_for("login"))

    conexao = conectar()
    erro = request.args.get("erro", "")

    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        descricao = request.form.get("descricao", "").strip()

        try:
            centavos = converter_valor(
                request.form.get("valor", "")
            )

            if not nome:
                erro = "Informe o nome do serviço."

            else:
                conexao.execute("""
                    INSERT INTO servicos
                    (nome, descricao, valor_centavos)
                    VALUES (?, ?, ?)
                """, (nome, descricao, centavos))

                conexao.commit()
                conexao.close()

                return redirect(url_for("servicos.listar"))

        except (DecimalException, ValueError):
            erro = "Informe um valor válido."

    servicos = conexao.execute("""
        SELECT * FROM servicos ORDER BY nome
    """).fetchall()

    conexao.close()

    return render_template(
        "servicos.html",
        servicos=servicos,
        erro=erro
    )


@bp.route("/servicos/<int:id>/editar", methods=["GET", "POST"])
def editar(id):
    if "usuario_id" not in session:
        return redirect(url_for("login"))

    conexao = conectar()
    erro = ""

    servico = conexao.execute("""
        SELECT * FROM servicos WHERE id = ?
    """, (id,)).fetchone()

    if not servico:
        conexao.close()
        return "Serviço não encontrado.", 404

    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        descricao = request.form.get("descricao", "").strip()

        try:
            centavos = converter_valor(
                request.form.get("valor", "")
            )

            if not nome:
                erro = "Informe o nome do serviço."

            else:
                conexao.execute("""
                    UPDATE servicos
                    SET nome = ?, descricao = ?,
                        valor_centavos = ?
                    WHERE id = ?
                """, (nome, descricao, centavos, id))

                conexao.commit()
                conexao.close()

                return redirect(url_for("servicos.listar"))

        except (DecimalException, ValueError):
            erro = "Informe um valor válido."

    conexao.close()

    return render_template(
        "editar_servico.html",
        servico=servico,
        erro=erro
    )


@bp.route("/servicos/<int:id>/excluir", methods=["POST"])
def excluir(id):
    if "usuario_id" not in session:
        return redirect(url_for("login"))

    conexao = conectar()

    try:
        conexao.execute("""
            DELETE FROM servicos WHERE id = ?
        """, (id,))

        conexao.commit()

    except sqlite3.IntegrityError:
        conexao.rollback()

        return redirect(url_for(
            "servicos.listar",
            erro="Não é possível excluir um serviço vinculado a ordens de serviço."
        ))

    finally:
        conexao.close()

    return redirect(url_for("servicos.listar"))

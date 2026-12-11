
import sqlite3
import re
from flask import Blueprint, request, session, redirect, url_for
from flask import render_template
from banco import conectar

bp = Blueprint("veiculos", __name__)


def placa_valida(placa):
    modelo_antigo = r"[A-Z]{3}[0-9]{4}"
    modelo_mercosul = r"[A-Z]{3}[0-9][A-Z][0-9]{2}"

    return bool(
        re.fullmatch(modelo_antigo, placa)
        or re.fullmatch(modelo_mercosul, placa)
    )


@bp.route("/veiculos", methods=["GET", "POST"])
def listar():
    if "usuario_id" not in session:
        return redirect(url_for("login"))

    conexao = conectar()
    erro = request.args.get("erro", "")

    if request.method == "POST":
        cliente_id = request.form.get("cliente_id")
        marca = request.form.get("marca", "").strip()
        modelo = request.form.get("modelo", "").strip()
        placa = request.form.get("placa", "").strip().upper()
        placa = placa.replace("-", "").replace(" ", "")
        ano = request.form.get("ano") or None
        cor = request.form.get("cor", "").strip()

        if not cliente_id or not marca or not modelo or not placa:
            erro = "Preencha os campos obrigatórios."

        elif not placa_valida(placa):
            erro = "Placa inválida. Utilize ABC1234 ou ABC1D23."

        else:
            try:
                conexao.execute("""
                    INSERT INTO veiculos
                    (cliente_id, marca, modelo, placa, ano, cor)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (cliente_id, marca, modelo, placa, ano, cor))

                conexao.commit()
                conexao.close()

                return redirect(url_for("veiculos.listar"))

            except sqlite3.IntegrityError:
                conexao.rollback()
                erro = "Placa já cadastrada ou cliente inválido."

    clientes = conexao.execute("""
        SELECT id, nome FROM clientes ORDER BY nome
    """).fetchall()

    veiculos = conexao.execute("""
        SELECT veiculos.*, clientes.nome AS proprietario
        FROM veiculos
        JOIN clientes ON clientes.id = veiculos.cliente_id
        ORDER BY veiculos.id DESC
    """).fetchall()

    conexao.close()

    return render_template(
        "veiculos.html",
        clientes=clientes,
        veiculos=veiculos,
        erro=erro
    )


@bp.route("/veiculos/<int:id>/editar", methods=["GET", "POST"])
def editar(id):
    if "usuario_id" not in session:
        return redirect(url_for("login"))

    conexao = conectar()
    erro = ""

    veiculo = conexao.execute("""
        SELECT veiculos.*, clientes.nome AS proprietario
        FROM veiculos
        JOIN clientes ON clientes.id = veiculos.cliente_id
        WHERE veiculos.id = ?
    """, (id,)).fetchone()

    if not veiculo:
        conexao.close()
        return "Veículo não encontrado.", 404

    if request.method == "POST":
        marca = request.form.get("marca", "").strip()
        modelo = request.form.get("modelo", "").strip()
        placa = request.form.get("placa", "").strip().upper()
        placa = placa.replace("-", "").replace(" ", "")
        ano = request.form.get("ano") or None
        cor = request.form.get("cor", "").strip()

        if not marca or not modelo or not placa:
            erro = "Preencha os campos obrigatórios."

        elif not placa_valida(placa):
            erro = "Placa inválida. Utilize ABC1234 ou ABC1D23."

        else:
            try:
                conexao.execute("""
                    UPDATE veiculos
                    SET marca = ?, modelo = ?, placa = ?,
                        ano = ?, cor = ?
                    WHERE id = ?
                """, (marca, modelo, placa, ano, cor, id))

                conexao.commit()
                conexao.close()

                return redirect(url_for("veiculos.listar"))

            except sqlite3.IntegrityError:
                conexao.rollback()
                erro = "Esta placa já está cadastrada."

    conexao.close()

    return render_template(
        "editar_veiculo.html",
        veiculo=veiculo,
        erro=erro
    )


@bp.route("/veiculos/<int:id>/excluir", methods=["POST"])
def excluir(id):
    if "usuario_id" not in session:
        return redirect(url_for("login"))

    conexao = conectar()

    try:
        conexao.execute("""
            DELETE FROM veiculos WHERE id = ?
        """, (id,))

        conexao.commit()

    except sqlite3.IntegrityError:
        conexao.rollback()

        return redirect(url_for(
            "veiculos.listar",
            erro="Não é possível excluir um veículo vinculado a ordens de serviço."
        ))

    finally:
        conexao.close()

    return redirect(url_for("veiculos.listar"))

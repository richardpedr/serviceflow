from flask import Blueprint, request, session, redirect, url_for
from flask import render_template
from banco import conectar


bp = Blueprint("ordens", __name__)


@bp.route("/ordens", methods=["GET", "POST"])
def listar():
    if "usuario_id" not in session:
        return redirect(url_for("login"))

    conexao = conectar()
    erro = ""

    if request.method == "POST":
        cliente_id = request.form.get("cliente_id")
        veiculo_id = request.form.get("veiculo_id") or None
        servico_id = request.form.get("servico_id")
        descricao = request.form.get("descricao", "").strip()
        previsao = request.form.get("previsao") or None

        cliente = conexao.execute(
            "SELECT id FROM clientes WHERE id = ?",
            (cliente_id,)
        ).fetchone()

        servico = conexao.execute(
            "SELECT * FROM servicos WHERE id = ?",
            (servico_id,)
        ).fetchone()

        veiculo_valido = True

        if veiculo_id:
            veiculo = conexao.execute("""
                SELECT id FROM veiculos
                WHERE id = ? AND cliente_id = ?
            """, (veiculo_id, cliente_id)).fetchone()

            veiculo_valido = veiculo is not None

        if not cliente or not servico:
            erro = "Selecione um cliente e um servico validos."

        elif not veiculo_valido:
            erro = "O veiculo nao pertence ao cliente selecionado."

        else:
            
            conexao.execute("""
                INSERT INTO ordens_servico (
                    cliente_id, veiculo_id, servico_id,
                    descricao, valor_centavos,
                    previsao_entrega
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                cliente_id,
                veiculo_id,
                servico_id,
                descricao,
                servico["valor_centavos"],
                previsao
            ))


            conexao.commit()
            conexao.close()

            return redirect(url_for("ordens.listar"))

    clientes = conexao.execute(
        "SELECT * FROM clientes ORDER BY nome"
    ).fetchall()

    veiculos = conexao.execute(
        "SELECT * FROM veiculos ORDER BY modelo"
    ).fetchall()

    servicos = conexao.execute(
        "SELECT * FROM servicos ORDER BY nome"
    ).fetchall()

    ordens = conexao.execute("""
        SELECT
            o.*,
            c.nome AS cliente,
            s.nome AS servico,
            v.modelo AS veiculo,
            v.placa AS placa
        FROM ordens_servico o
        JOIN clientes c ON c.id = o.cliente_id
        JOIN servicos s ON s.id = o.servico_id
        LEFT JOIN veiculos v ON v.id = o.veiculo_id
        ORDER BY o.id DESC
    """).fetchall()

    conexao.close()

    return render_template("ordens.html", clientes=clientes, veiculos=veiculos,
         servicos=servicos, ordens=ordens, erro=erro)

@bp.route("/ordens/<int:id>/editar", methods=["GET", "POST"])
def editar(id):
    from decimal import Decimal, InvalidOperation

    if "usuario_id" not in session:
        return redirect(url_for("login"))

    conexao = conectar()
    erro = ""

    ordem = conexao.execute("""
        SELECT o.*, c.nome AS cliente, s.nome AS servico
        FROM ordens_servico o
        JOIN clientes c ON c.id = o.cliente_id
        JOIN servicos s ON s.id = o.servico_id
        WHERE o.id = ?
    """, (id,)).fetchone()

    if not ordem:
        conexao.close()
        return "Ordem nao encontrada.", 404

    status_validos = [
        "Pendente",
        "Em andamento",
        "Concluido",
        "Entregue",
        "Cancelado"
    ]

    pagamentos_validos = ["Pendente", "Pago"]

    if request.method == "POST":
        status = request.form.get("status")
        pagamento = request.form.get("pagamento")
        descricao = request.form.get("descricao", "").strip()
        previsao = request.form.get("previsao") or None
        veiculo_id = request.form.get("veiculo_id") or None

        try:
            valor = Decimal(
                request.form.get("valor", "").replace(",", ".")
            )

            if not valor.is_finite() or valor < 0:
                raise ValueError()

            centavos = valor * 100

            if centavos != centavos.to_integral_value():
                raise ValueError()

            if centavos > 999999999:
                raise ValueError()

            if status not in status_validos:
                raise ValueError()

            if pagamento not in pagamentos_validos:
                raise ValueError()

            if veiculo_id:
                veiculo = conexao.execute("""
                    SELECT id FROM veiculos
                    WHERE id = ? AND cliente_id = ?
                """, (veiculo_id, ordem["cliente_id"])).fetchone()

                if not veiculo:
                    raise ValueError()

            conexao.execute("""
                UPDATE ordens_servico
                SET status = ?,
                    pagamento = ?,
                    descricao = ?,
                    previsao_entrega = ?,
                    veiculo_id = ?,
                    valor_centavos = ?
                WHERE id = ?
            """, (
                status, pagamento, descricao,
                previsao, veiculo_id, int(centavos), id
            ))

            conexao.commit()
            conexao.close()

            return redirect(url_for("ordens.listar"))

        except (InvalidOperation, ValueError):
            erro = "Verifique os dados informados."

    veiculos = conexao.execute("""
        SELECT * FROM veiculos
        WHERE cliente_id = ?
        ORDER BY modelo
    """, (ordem["cliente_id"],)).fetchall()

    conexao.close()

    return render_template("editar_ordem.html", ordem=ordem, veiculos=veiculos,
         status_validos=status_validos,
         pagamentos_validos=pagamentos_validos,
         erro=erro)




@bp.route("/ordens/<int:id>/imprimir")
def imprimir(id):
    if "usuario_id" not in session:
        return redirect(url_for("login"))

    conexao = conectar()

    try:
        ordem = conexao.execute("""
            SELECT
                o.*,
                c.nome AS cliente,
                c.telefone AS telefone,
                c.email AS email,
                s.nome AS servico,
                v.marca AS marca,
                v.modelo AS modelo,
                v.placa AS placa,
                v.ano AS ano,
                v.cor AS cor
            FROM ordens_servico o
            JOIN clientes c ON c.id = o.cliente_id
            JOIN servicos s ON s.id = o.servico_id
            LEFT JOIN veiculos v ON v.id = o.veiculo_id
            WHERE o.id = ?
        """, (id,)).fetchone()

    finally:
        conexao.close()

    if not ordem:
        return "Ordem não encontrada.", 404

    return render_template(
        "imprimir_ordem.html",
        ordem=ordem
    )

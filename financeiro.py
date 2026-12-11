
from flask import Blueprint, request, session, redirect, url_for
from flask import render_template
from banco import conectar
from datetime import date, timedelta
from calendar import monthrange

bp = Blueprint("financeiro", __name__)


@bp.route("/financeiro")
def relatorio():
    if "usuario_id" not in session:
        return redirect(url_for("login"))

    periodo = request.args.get("periodo", "todos")
    data_inicial = request.args.get("data_inicial", "")
    data_final = request.args.get("data_final", "")

    erro = ""
    hoje = date.today()

    filtros = ["o.status != 'Cancelado'"]
    parametros = []

    try:
        deslocamento = int(request.args.get("deslocamento", 0))

        if periodo not in [
            "todos", "semanal", "mensal",
            "anual", "personalizado"
        ]:
            raise ValueError()

        if periodo == "semanal":
            inicio = hoje - timedelta(days=hoje.weekday())
            inicio += timedelta(weeks=deslocamento)
            fim = inicio + timedelta(days=6)

            data_inicial = inicio.isoformat()
            data_final = fim.isoformat()

        elif periodo == "mensal":
            mes_total = hoje.year * 12 + hoje.month - 1
            mes_total += deslocamento

            ano, mes = divmod(mes_total, 12)
            mes += 1

            inicio = date(ano, mes, 1)
            fim = date(ano, mes, monthrange(ano, mes)[1])

            data_inicial = inicio.isoformat()
            data_final = fim.isoformat()

        elif periodo == "anual":
            ano = hoje.year + deslocamento

            data_inicial = date(ano, 1, 1).isoformat()
            data_final = date(ano, 12, 31).isoformat()

        elif periodo == "todos":
            if data_inicial or data_final:
                periodo = "personalizado"
            else:
                data_inicial = ""
                data_final = ""

        if data_inicial:
            data_inicial = date.fromisoformat(
                data_inicial
            ).isoformat()

        if data_final:
            data_final = date.fromisoformat(
                data_final
            ).isoformat()

        if data_inicial and data_final:
            if data_inicial > data_final:
                raise ValueError()

        if data_inicial:
            filtros.append("DATE(o.criado_em) >= ?")
            parametros.append(data_inicial)

        if data_final:
            filtros.append("DATE(o.criado_em) <= ?")
            parametros.append(data_final)

    except (ValueError, OverflowError):
        erro = "Informe um período válido."
        deslocamento = 0

    ordens = []

    if not erro:
        conexao = conectar()

        try:
            ordens = conexao.execute("""
                SELECT
                    o.*,
                    c.nome AS cliente,
                    s.nome AS servico,
                    v.placa AS placa
                FROM ordens_servico o
                JOIN clientes c ON c.id = o.cliente_id
                JOIN servicos s ON s.id = o.servico_id
                LEFT JOIN veiculos v ON v.id = o.veiculo_id
                WHERE """ + " AND ".join(filtros) + """
                ORDER BY o.criado_em DESC, o.id DESC
            """, parametros).fetchall()

        finally:
            conexao.close()

    recebido = sum(
        o["valor_centavos"]
        for o in ordens
        if o["pagamento"] == "Pago"
    )

    pendente = sum(
        o["valor_centavos"]
        for o in ordens
        if o["pagamento"] == "Pendente"
    )

    total = recebido + pendente

    percentual_recebido = round(
        recebido / total * 100, 1
    ) if total else 0

    percentual_pendente = round(
        100 - percentual_recebido, 1
    ) if total else 0

    return render_template(
        "financeiro.html",
        ordens=ordens,
        recebido=recebido,
        pendente=pendente,
        total=total,
        percentual_recebido=percentual_recebido,
        percentual_pendente=percentual_pendente,
        data_inicial=data_inicial,
        data_final=data_final,
        periodo=periodo,
        deslocamento=deslocamento,
        erro=erro
    )

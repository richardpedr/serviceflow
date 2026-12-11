
import re
from flask import Blueprint, request, render_template
from banco import conectar

bp = Blueprint("acompanhamento", __name__)


@bp.route("/acompanhar", methods=["GET", "POST"])
def consultar():
    ordens = []
    erro = ""

    if request.method == "POST":

        placa = request.form.get("placa", "").strip().upper()
        placa = placa.replace("-", "").replace(" ", "")

        telefone = request.form.get("telefone", "").strip()

        if not re.fullmatch(r"[A-Z]{3}[0-9][A-Z0-9][0-9]{2}", placa):
            erro = "Informe uma placa válida."

        elif not re.fullmatch(r"[0-9]{4}", telefone):
            erro = "Informe os quatro últimos dígitos do telefone."

        else:
            conexao = conectar()

            try:
                resultados = conexao.execute("""
                    SELECT
                        o.id,
                        o.status,
                        o.previsao_entrega,
                        s.nome AS servico,
                        c.telefone
                    FROM ordens_servico o
                    JOIN servicos s ON s.id = o.servico_id
                    JOIN veiculos v ON v.id = o.veiculo_id
                    JOIN clientes c ON c.id = o.cliente_id
                    WHERE v.placa = ?
                    AND v.cliente_id = o.cliente_id
                    ORDER BY o.id DESC
                """, (placa,)).fetchall()

                for resultado in resultados:
                    numero = re.sub(
                        r"[^0-9]", "",
                        resultado["telefone"] or ""
                    )

                    if len(numero) >= 8 and numero[-4:] == telefone:
                        ordem = dict(resultado)
                        ordem.pop("telefone", None)
                        ordens.append(ordem)

                if not ordens:
                    erro = "Nenhum serviço encontrado. Confira os dados."

            finally:
                conexao.close()

    return render_template(
        "acompanhamento.html",
        ordens=ordens,
        erro=erro
    )

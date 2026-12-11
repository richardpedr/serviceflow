
from flask import Flask, request, session, redirect, url_for
from flask import render_template
from banco import conectar
from werkzeug.security import check_password_hash
from clientes import bp
from veiculos import bp as bp_veiculos
from servicos import bp as bp_servicos
from ordens import bp as bp_ordens
from acompanhamento import bp as bp_acompanhamento
from financeiro import bp as bp_financeiro
from pathlib import Path
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_wtf.csrf import CSRFProtect
import os



app = Flask(__name__)

PRODUCAO = os.environ.get("PRODUCAO") == "1"

app.secret_key = os.environ.get("SECRET_KEY")

if not app.secret_key:
    if PRODUCAO:
        raise RuntimeError("Configure a variável SECRET_KEY.")

    app.secret_key = (
        Path(__file__).parent / ".secret_key"
    ).read_text(encoding="utf-8").strip()

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=PRODUCAO
)

csrf = CSRFProtect(app)

redis_url = os.environ.get("REDIS_URL")

if PRODUCAO and not redis_url:
    raise RuntimeError("Configure a variável REDIS_URL.")

limiter = Limiter(
    get_remote_address,
    app=app,
    storage_uri=redis_url or "memory://"
)

app.register_blueprint(bp)
app.register_blueprint(bp_veiculos)
app.register_blueprint(bp_servicos)
app.register_blueprint(bp_ordens)
app.register_blueprint(bp_acompanhamento)
app.register_blueprint(bp_financeiro)
app.view_functions["acompanhamento.consultar"] = limiter.limit(
    "5 per 15 minutes",
    methods=["POST"]
)(app.view_functions["acompanhamento.consultar"])

@app.route("/")
def inicio():
    if "usuario_id" not in session:
        return redirect(url_for("login"))

    conexao = conectar()

    total_clientes = conexao.execute(
        "SELECT COUNT(*) FROM clientes"
    ).fetchone()[0]

    total_veiculos = conexao.execute(
        "SELECT COUNT(*) FROM veiculos"
    ).fetchone()[0]

    total_servicos = conexao.execute(
        "SELECT COUNT(*) FROM servicos"
    ).fetchone()[0]

    total_ordens = conexao.execute(
        "SELECT COUNT(*) FROM ordens_servico"
    ).fetchone()[0]

    pendentes = conexao.execute("""
        SELECT COUNT(*) FROM ordens_servico
        WHERE status = 'Pendente'
    """).fetchone()[0]

    andamento = conexao.execute("""
        SELECT COUNT(*) FROM ordens_servico
        WHERE status = 'Em andamento'
    """).fetchone()[0]

    concluidos = conexao.execute("""
        SELECT COUNT(*) FROM ordens_servico
        WHERE status IN ('Concluido', 'Entregue')
    """).fetchone()[0]

    recebidos = conexao.execute("""
        SELECT COALESCE(SUM(valor_centavos), 0)
        FROM ordens_servico
        WHERE pagamento = 'Pago'
        AND status != 'Cancelado'
    """).fetchone()[0]

    a_receber = conexao.execute("""
        SELECT COALESCE(SUM(valor_centavos), 0)
        FROM ordens_servico
        WHERE pagamento = 'Pendente'
        AND status != 'Cancelado'
    """).fetchone()[0]

    conexao.close()

    def moeda(centavos):
        return f"{centavos / 100:.2f}".replace(".", ",")

    return render_template(
        "dashboard.html",
        total_clientes=total_clientes,
        total_veiculos=total_veiculos,
        total_servicos=total_servicos,
        total_ordens=total_ordens,
        pendentes=pendentes,
        andamento=andamento,
        concluidos=concluidos,
        recebidos=moeda(recebidos),
        a_receber=moeda(a_receber)
    )


@app.route("/login", methods=["GET", "POST"])
@limiter.limit(
    "5 per 15 minutes",
    methods=["POST"],
    deduct_when=lambda resposta: resposta.status_code == 200
)
def login():
    erro = ""

    if request.method == "POST":
        usuario = request.form.get("usuario", "").strip()
        senha = request.form.get("senha", "")

        conexao = conectar()

        admin = conexao.execute(
            "SELECT * FROM usuarios WHERE usuario = ?",
            (usuario,)
        ).fetchone()

        conexao.close()

        if admin and check_password_hash(admin["senha"], senha):
            session.clear()
            session["usuario_id"] = admin["id"]

            return redirect(url_for("inicio"))

        erro = "Usuário ou senha incorretos!"

    return render_template(
        "login.html",
        erro=erro
    )


@app.route("/sair", methods=["POST"])
def sair():
    session.clear()
    return redirect(url_for("login"))

@app.errorhandler(429)
def limite_excedido(erro):
    if request.path == "/acompanhar":
        return render_template(
            "acompanhamento.html",
            ordens=[],
            erro="Muitas consultas. Aguarde 15 minutos e tente novamente."
        ), 429

    return render_template(
        "login.html",
        erro="Muitas tentativas de login. Aguarde 15 minutos."
    ), 429

@app.after_request
def proteger_resposta(resposta):
    resposta.headers["Cache-Control"] = "no-store"
    resposta.headers["X-Content-Type-Options"] = "nosniff"
    resposta.headers["X-Frame-Options"] = "DENY"
    resposta.headers["Referrer-Policy"] = "no-referrer"
    return resposta

if __name__ == "__main__":
    app.run(debug=False)

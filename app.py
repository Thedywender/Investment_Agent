import sqlite3
from datetime import datetime, timedelta

from flask import Flask, render_template, request

app = Flask(__name__)
DB = "database.db"


def init_db():
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS carteira (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT,
                categoria TEXT,
                produto TEXT,
                valor REAL
            )
        """
        )
        conn.commit()

        # Cria a tabela metas se não existir
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS metas (
                categoria TEXT PRIMARY KEY,
                valor REAL
            )
        """
        )
        # Insere metas padrões
        metas_iniciais = [
            ("Reserva Emergência", 600),
            ("Renda Fixa IPCA+", 600),
            ("Fundos Imobiliários", 400),
            ("ETF Renda Variável", 200),
            ("Cripto (opcional)", 100),
            ("Oportunidades", 100),
        ]
        for categoria, valor in metas_iniciais:
            cursor.execute(
                "INSERT OR IGNORE INTO metas (categoria, valor) VALUES (?, ?)",
                (categoria, valor),
            )


def salvar_aporte(data, categoria, produto, valor):
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        cursor.execute(
            (
                "INSERT INTO carteira (data, categoria, produto, valor) "
                "VALUES (?, ?, ?, ?)"
            ),
            (data, categoria, produto, valor),
        )
        conn.commit()


def carregar_aportes():
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM carteira ORDER BY id DESC LIMIT 5")
        ultimos = cursor.fetchall()
        cursor.execute(
            "SELECT categoria, SUM(valor) FROM carteira GROUP BY categoria"
        )
        resumo = cursor.fetchall()
    return ultimos, resumo


def obter_categorias():
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT categoria FROM metas ORDER BY categoria")
        categorias = [row[0] for row in cursor.fetchall()]
    return categorias


def verificar_metas_semanais():
    hoje = datetime.now()
    inicio_semana = hoje - timedelta(days=hoje.weekday())

    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()

        # Obtem metas
        cursor.execute("SELECT categoria, valor FROM metas")
        metas = {cat: val for cat, val in cursor.fetchall()}

        # Obtem aportes da semana
        cursor.execute(
            """
            SELECT categoria, SUM(valor)
            FROM carteira
            WHERE data >= ?
            GROUP BY categoria
        """,
            (inicio_semana.strftime("%Y-%m-%d"),),
        )
        aportes = {cat: val for cat, val in cursor.fetchall()}

    # Calcula se meta semanal foi atingida
    atrasadas = []
    for categoria, meta_mensal in metas.items():
        meta_semanal = meta_mensal
        valor_aportado = aportes.get(categoria, 0)
        if valor_aportado < meta_semanal:
            atrasadas.append(
                f"{categoria} (faltam R$ {meta_semanal - valor_aportado:.2f})"
            )

    return atrasadas


@app.route("/", methods=["GET", "POST"])
def index():
    mensagem = ""
    if request.method == "POST":
        data = datetime.now().strftime("%Y-%m-%d")
        categoria = request.form["categoria"]
        produto = request.form["produto"]
        valor = float(request.form["valor"])
        salvar_aporte(data, categoria, produto, valor)
        mensagem = f"Aporte em {produto} salvo com sucesso!"

    ultimos, resumo = carregar_aportes()
    atrasadas = verificar_metas_semanais()
    categorias = obter_categorias()
    return render_template(
        "index.html",
        carteira=ultimos,
        resumo=resumo,
        mensagem=mensagem,
        atrasadas=atrasadas,
        categorias=categorias,
    )


if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5001)

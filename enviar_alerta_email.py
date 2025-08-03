import os
import smtplib
import sqlite3
from datetime import datetime, timedelta
from email.message import EmailMessage

from dotenv import load_dotenv

load_dotenv()
DB = "database.db"


def verificar_metas_semanais():
    hoje = datetime.now()
    inicio_semana = hoje - timedelta(days=hoje.weekday())

    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT categoria, valor FROM metas")
        metas = {cat: val for cat, val in cursor.fetchall()}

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

    atrasadas = []
    for categoria, meta_mensal in metas.items():
        meta_semanal = meta_mensal / 4
        valor_aportado = aportes.get(categoria, 0)
        if valor_aportado < meta_semanal:
            atrasadas.append(
                f"{categoria} (meta mensal: R$ {meta_mensal:.2f})"
            )

    return atrasadas


def enviar_email(destinatario, senha_app):
    metas_atrasadas = verificar_metas_semanais()
    if not metas_atrasadas:
        print("✅ Todas as metas semanais foram atingidas.")
        return

    corpo = "⚠️ Você ainda não atingiu a meta mensal nas seguintes categorias:"
    corpo += "\n".join(metas_atrasadas)
    corpo += (
        "\n\n📆 Este é um lembrete semanal automático"
        " do seu Agente de Investimentos."
    )

    msg = EmailMessage()
    msg.set_content(corpo)
    msg["Subject"] = "🚨 Alerta: Metas de Investimento Não Atingidas"
    msg["From"] = "thedywender1@gmail.com"
    msg["To"] = destinatario

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login("thedywender1@gmail.com", senha_app)
        smtp.send_message(msg)

    print("📧 E-mail enviado com sucesso.")


# --- EXECUÇÃO MANUAL ---
# ⚠️ Substitua pela sua senha de app abaixo antes de executar:

enviar_email("thedywender1@gmail.com", os.getenv("SENHA_APP"))

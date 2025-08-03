# Agente de Investimentos

Web App simples em Flask com SQLite para acompanhar seus aportes mensais, metas e categorias.

## Como rodar

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install flask
python app.py
```

Acesse no navegador: http://localhost:5000

Excelente decisão, Thedy! Antes de avançar, ter uma documentação clara sobre **como executar, manter e monitorar** seu projeto é essencial.

Abaixo está um guia completo (como se fosse uma documentação interna), que você pode salvar como `README.md` ou `guia.txt` no seu projeto.

---

# 📘 Guia de Execução e Manutenção — Agente de Investimentos

---

## 📁 Estrutura do Projeto

```
projeto_investimentos/
├── app.py                    # Web app Flask
├── enviar_alerta_email.py   # Script de envio automático
├── database.db               # Banco de dados SQLite
├── .env                      # Senha de app protegida
├── criar_metas.sql          # Script opcional para recriar metas
├── templates/index.html     # Interface web
├── static/style.css         # Estilo visual da aplicação
├── log_agente_email.txt     # Log de envios por e-mail (gerado pelo cron)
```

---

## 🚀 Como Rodar a Aplicação Web Manualmente

1. Abra o terminal no diretório do projeto:

```bash
cd /home/thedy/Documentos/Personal\ Projects/projeto_investimentos
```

2. Ative o ambiente virtual:

```bash
source .venv/bin/activate
```

3. Execute o app:

```bash
python app.py
```

4. Acesse no navegador:

```
http://localhost:5000
```

---

## 📬 Como Rodar o Envio de E-mail Manualmente

1. Com o ambiente ativado:

```bash
source .venv/bin/activate
```

2. Execute o script:

```bash
python enviar_alerta_email.py
```

---

## 🔁 Como Funciona o Agendamento Automático (`cron`)

- O script `enviar_alerta_email.py` está **agendado para rodar toda segunda-feira às 8h da manhã**
- O agendamento foi salvo usando `crontab`

### Para visualizar o agendamento:

```bash
crontab -l
```

Você verá algo como:

```bash
0 8 * * 1 /home/thedy/.../python /home/thedy/.../enviar_alerta_email.py >> /home/thedy/.../log_agente_email.txt 2>&1
```

---

## 🛠 Como Editar o Cron com o `nano`

```bash
crontab -e
```

- Se aparecer o menu “Choose editor”, digite `1` para escolher o **nano**
- No nano:

  - `Ctrl + O` → salva
  - `Ctrl + X` → sai

---

## 🔐 Senha Segura com `.env`

O `.env` contém sua senha do Gmail, protegida assim:

```
GMAIL_APP_PASSWORD=sua_senha_gerada
```

O script lê essa variável com `python-dotenv`, e nunca salva diretamente a senha no código.

---

## 🧪 Teste Manual de Cron

Para simular o que o cron executa:

```bash
/home/thedy/Documentos/Personal\ Projects/projeto_investimentos/.venv/bin/python /home/thedy/Documentos/Personal\ Projects/projeto_investimentos/enviar_alerta_email.py
```

---

## 📝 Visualizar Logs

Você pode ver se o cron rodou corretamente com:

```bash
cat "/home/thedy/Documentos/Personal Projects/projeto_investimentos/log_agente_email.txt"
```

---

## 🧠 Dicas Finais

| Ação                               | Comando rápido                              |
| ---------------------------------- | ------------------------------------------- |
| Ativar ambiente virtual            | `source .venv/bin/activate`                 |
| Rodar app web                      | `python app.py`                             |
| Rodar alerta manualmente           | `python enviar_alerta_email.py`             |
| Editar tarefas agendadas (cron)    | `crontab -e`                                |
| Ver tarefas agendadas              | `crontab -l`                                |
| Ver saída do cron                  | `cat log_agente_email.txt`                  |
| Atualizar senha do Gmail no `.env` | Edite `.env` com `nano .env` ou `code .env` |

---

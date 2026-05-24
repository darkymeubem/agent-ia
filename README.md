# FinanceHelper — Agente de Finanças Pessoais

Agente conversacional que ajuda a organizar finanças pessoais usando Google Gemini.

## Como rodar

```bash
# 1. Instale as dependências
pip install -r requirements.txt

# 2. Configure sua chave de API (obtenha grátis em console.groq.com)
cp .env.example .env
# Edite .env e cole sua GROQ_API_KEY

# 3. Execute
streamlit run agent.py
```

Abre automaticamente no browser em `http://localhost:8501`.

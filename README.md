# FinanceHelper — Agente de Finanças Pessoais

Agente conversacional que ajuda a organizar finanças pessoais.

## Observação sobre a API

O projeto foi desenvolvido originalmente com Google Gemini, mas a chave de API apresentou problemas de cota (erro `free_tier_requests limit: 0`) mesmo com plano pago. Por isso, foi migrado para o **Groq** (modelo `llama-3.3-70b-versatile`), que oferece tier gratuito funcional sem necessidade de cartão de crédito. A lógica do agente, o system prompt e o histórico multi-turn permanecem idênticos — apenas o provedor de LLM foi trocado.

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

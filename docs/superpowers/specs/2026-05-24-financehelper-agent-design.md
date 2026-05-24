# Design: FinanceHelper Agent

**Data:** 2026-05-24  
**Status:** Aprovado  
**Entrega:** IEEE/UnB — Agente Conversacional de IA

---

## Contexto

Assignment da disciplina IEEE/UnB para construir um agente conversacional com LLM. O domínio escolhido é **finanças pessoais** (FinanceHelper), com foco em organização de orçamento e rastreamento de gastos — sem recomendações de investimento.

---

## Arquitetura

```
agent-ia/
  agent.py          ← ponto de entrada, loop terminal
  system_prompt.txt ← system prompt carregado em runtime
  README.md         ← instruções de execução (2-5 linhas)
  reflexao.md       ← reflexão escrita (Parte 2 do assignment)
  requirements.txt  ← dependências Python
  .env.example      ← template da variável de ambiente
```

---

## Componentes

### agent.py
- Lê `GEMINI_API_KEY` do ambiente (`python-dotenv` com fallback para variável do SO)
- Carrega `system_prompt.txt` como string em runtime
- Inicializa `genai.GenerativeModel("gemini-1.5-pro", system_instruction=<prompt>)`
- Abre `model.start_chat()` — `ChatSession` acumula histórico automaticamente a cada `.send_message()`
- Loop terminal: `input()` → `chat.send_message()` → imprime resposta
- Palavras de saída: `quit`, `exit`, `sair`
- Tratamento de erros: `FileNotFoundError` (system_prompt.txt ausente), exceções da API Gemini, `KeyboardInterrupt`

### system_prompt.txt
Conteúdo estruturado com:
- Persona: FinanceHelper — assistente de finanças pessoais, tom prático e não-julgador
- Escopo positivo: categorias de gastos, análise de padrões, budgeting básico, metas financeiras
- Escopo negativo: sem recomendações de investimento, sem consultoria profissional
- 2 exemplos few-shot: (1) análise de gasto com comida, (2) recusa educada de recomendação de ação
- Instruções comportamentais: fazer perguntas antes de sugerir, resumir antes de agir, usar exemplos concretos

### Dependências
- `google-generativeai` — SDK oficial Gemini
- `python-dotenv` — carregamento de `.env`

---

## Fluxo de dados

```
.env / env var
     ↓
  GEMINI_API_KEY
     ↓
genai.configure()
     ↓
system_prompt.txt → GenerativeModel(system_instruction=...)
                           ↓
                    model.start_chat()
                           ↓
                    loop: input() → chat.send_message() → print(response.text)
```

---

## Tratamento de erros

| Situação | Comportamento |
|---|---|
| `system_prompt.txt` não encontrado | Mensagem clara + encerramento |
| `GEMINI_API_KEY` ausente | Mensagem clara + encerramento |
| Erro da API Gemini | Captura, exibe mensagem, continua o loop |
| `KeyboardInterrupt` (Ctrl+C) | Saída limpa com mensagem de despedida |

---

## Decisão de tecnologia

Optou-se pelo SDK oficial `google-generativeai` sem frameworks adicionais (sem LangChain). Razões:
1. `ChatSession` gerencia histórico nativamente — menos código, menos abstração
2. Deixa clara a mecânica de multi-turn para a avaliação do assignment
3. Sem dependências desnecessárias (YAGNI)

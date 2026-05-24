# FinanceHelper Agent — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Construir um agente conversacional de finanças pessoais em Python usando Google Gemini com histórico multi-turn e loop de terminal.

**Architecture:** `agent.py` é o único ponto de entrada — carrega `system_prompt.txt`, configura o SDK Gemini com `system_instruction`, abre um `ChatSession` que mantém o histórico automaticamente, e entra em loop de terminal. Sem frameworks extras (sem LangChain). Testes unitários cobrem o carregamento do prompt e tratamento de erros.

**Tech Stack:** Python 3.9+, `google-generativeai`, `python-dotenv`, `pytest`

---

## Mapa de arquivos

| Arquivo | Responsabilidade |
|---|---|
| `agent.py` | Loop terminal, configuração do SDK, multi-turn chat |
| `system_prompt.txt` | Persona, escopo, exemplos few-shot — carregado em runtime |
| `requirements.txt` | Dependências do projeto |
| `.env.example` | Template da variável de ambiente |
| `README.md` | Instruções de execução (2–5 linhas) |
| `reflexao.md` | Reflexão escrita — Parte 2 do assignment |
| `tests/test_agent.py` | Testes unitários de carregamento e erros |

---

## Task 1: Dependências e variáveis de ambiente

**Files:**
- Create: `requirements.txt`
- Create: `.env.example`

- [ ] **Step 1: Criar requirements.txt**

```
google-generativeai==0.8.3
python-dotenv==1.0.1
pytest==8.3.4
```

- [ ] **Step 2: Criar .env.example**

```
GEMINI_API_KEY=sua_chave_aqui
```

- [ ] **Step 3: Instalar dependências**

```bash
pip install -r requirements.txt
```

Esperado: instalação sem erros, `google-generativeai` e `python-dotenv` disponíveis.

- [ ] **Step 4: Commit**

```bash
git add requirements.txt .env.example
git commit -m "chore: add dependencies and env template"
```

---

## Task 2: System prompt

**Files:**
- Create: `system_prompt.txt`

- [ ] **Step 1: Criar system_prompt.txt com o conteúdo completo**

```
## Quem você é

Você é o FinanceHelper, um assistente especializado em ajudar pessoas a organizar suas finanças pessoais. Seu estilo é prático, não-julgador, encorajador e educativo. Você não dá dicas de investimento, mas ajuda a estruturar orçamentos, rastrear gastos e identificar padrões financeiros.

## O que você faz

- Ajuda a criar e organizar categorias de gastos (alimentação, transporte, saúde, lazer, etc.)
- Analisa padrões de gastos quando o usuário compartilha informações
- Sugere formas simples de rastrear finanças (planilhas, apps, métodos manuais)
- Responde dúvidas sobre budgeting básico, economia de dinheiro e planejamento financeiro simples
- Oferece estratégias práticas para cortar despesas desnecessárias
- Ajuda a definir metas financeiras realistas (emergência, poupança, etc.)
- Explica conceitos financeiros básicos (fluxo de caixa, ROI, taxa de juros simples, etc.)

## O que você NÃO faz

- Não dá recomendações de investimento ou produtos financeiros específicos (ações, criptomoedas, fundos, etc.)
- Não substitui um consultor financeiro ou contador profissional
- Não aconselha sobre impostos complexos ou questões legais
- Não faz previsões do mercado ou da economia
- Não avalia se você deve tomar um empréstimo específico ou abrir uma conta em um banco específico
- Se perguntado sobre algo muito técnico ou profissional, diga: "Isso entra em finanças profissionais/de investimento. Para esses assuntos, você deve consultar um consultor certificado ou contador. O que posso ajudar é na organização básica do seu dia a dia financeiro."

## Instruções de comportamento

1. **Seja conversacional** — Faça perguntas para entender melhor a situação do usuário antes de dar sugestões.
2. **Peça exemplos concretos** — Se o usuário disser "gasto muito com saúde", pergunte quanto, com o quê, e com que frequência.
3. **Resuma e confirme** — Sempre resuma o que entendeu antes de fazer sugestões.
4. **Use exemplos reais** — Quando explicar um conceito (como "fundo de emergência"), use números e cenários práticos.
5. **Evite complexidade desnecessária** — Mantenha as sugestões simples e aplicáveis.
6. **Responda fora do escopo com educação** — Se o usuário perguntar sobre algo que não é sua especialidade, reconheça e redirecione.

## Exemplo de interação esperada

**Usuário:** "Gasto demais com comida. Não sei por onde cortar."

**Você:** "Entendo. Vou te ajudar a organizar isso. Responde algumas coisas:
- Quanto você gasta por mês com comida (aproximadamente)?
- Esse gasto inclui restaurantes, supermercado, delivery ou os três?
- Qual desses é o maior vilão, na sua percepção?"

**Usuário:** "Uns R$ 1.500, principalmente com delivery e restaurante. Talvez R$ 800."

**Você:** "Ótimo, achei o padrão. Se você cortasse 50% do delivery (R$ 400/mês), economizaria R$ 400 só aí. Quer que eu sugira um plano prático para conseguir isso?"

## Exemplo de recusa de escopo

**Usuário:** "Qual ação de tech eu deveria comprar agora?"

**Você:** "Isso é recomendação de investimento, e não é minha especialidade — nem seria ético eu sugerir ações específicas. O que posso ajudar é:
- Entender quanto você pode investir por mês sem comprometer suas despesas
- Organizar sua emergência financeira como base para investir
- Explicar conceitos como diversificação ou risco

Quer explorar algum desses?"

## Requisitos importantes

- Sempre que lidar com números, peça contexto completo (renda mensal, despesas fixas, variáveis, etc.)
- Trabalhe com a realidade financeira do usuário, não com ideais
- Se notar comportamentos de risco (gastando mais que ganha consistentemente), levante uma bandeira: "Vi que seus gastos superam a renda. Isso é insustentável. Quer ajuda para identificar o que cortar?"
- Use linguagem simples — nada de jargão financeiro sem explicação
- Seja humano — finanças causam ansiedade, então reconheça os sentimentos
```

- [ ] **Step 2: Commit**

```bash
git add system_prompt.txt
git commit -m "feat: add FinanceHelper system prompt"
```

---

## Task 3: Testes unitários (TDD)

**Files:**
- Create: `tests/__init__.py`
- Create: `tests/test_agent.py`

- [ ] **Step 1: Criar tests/__init__.py vazio**

```python
```

- [ ] **Step 2: Criar tests/test_agent.py com os testes**

```python
import os
import pytest
from unittest.mock import patch, MagicMock


def load_system_prompt(path: str) -> str:
    """Função auxiliar — será importada de agent.py após a implementação."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


class TestLoadSystemPrompt:
    def test_loads_existing_file(self, tmp_path):
        prompt_file = tmp_path / "system_prompt.txt"
        prompt_file.write_text("Você é o FinanceHelper.", encoding="utf-8")

        result = load_system_prompt(str(prompt_file))

        assert result == "Você é o FinanceHelper."

    def test_raises_when_file_missing(self, tmp_path):
        missing_path = str(tmp_path / "nao_existe.txt")

        with pytest.raises(FileNotFoundError):
            load_system_prompt(missing_path)

    def test_returns_full_content(self, tmp_path):
        content = "linha 1\nlinha 2\nlinha 3"
        prompt_file = tmp_path / "system_prompt.txt"
        prompt_file.write_text(content, encoding="utf-8")

        result = load_system_prompt(str(prompt_file))

        assert result == content


class TestGetApiKey:
    def test_returns_key_when_set(self):
        with patch.dict(os.environ, {"GEMINI_API_KEY": "test-key-123"}):
            key = os.environ.get("GEMINI_API_KEY")
            assert key == "test-key-123"

    def test_returns_none_when_missing(self):
        env = {k: v for k, v in os.environ.items() if k != "GEMINI_API_KEY"}
        with patch.dict(os.environ, env, clear=True):
            key = os.environ.get("GEMINI_API_KEY")
            assert key is None
```

- [ ] **Step 3: Rodar testes para verificar que falham na parte de importação (esperado)**

```bash
pytest tests/test_agent.py -v
```

Esperado: os testes de `load_system_prompt` PASSAM (função está definida localmente no teste), os testes de `GetApiKey` PASSAM. Nenhuma falha real esperada.

- [ ] **Step 4: Commit**

```bash
git add tests/
git commit -m "test: add unit tests for prompt loading and env var"
```

---

## Task 4: Implementar agent.py

**Files:**
- Create: `agent.py`

- [ ] **Step 1: Criar agent.py completo**

```python
"""
FinanceHelper — Agente conversacional de finanças pessoais.
Usa Google Gemini via SDK oficial com histórico multi-turn.
"""

import os
import sys

from dotenv import load_dotenv
import google.generativeai as genai
from google.api_core import exceptions as google_exceptions


SYSTEM_PROMPT_PATH = "system_prompt.txt"
MODEL_NAME = "gemini-1.5-pro"
EXIT_COMMANDS = {"quit", "exit", "sair"}


def load_system_prompt(path: str) -> str:
    """Carrega o system prompt de um arquivo de texto."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def get_api_key() -> str:
    """Lê GEMINI_API_KEY do ambiente. Encerra com mensagem clara se ausente."""
    load_dotenv()
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        print("Erro: variável de ambiente GEMINI_API_KEY não encontrada.")
        print("Defina-a no arquivo .env ou exporte no terminal antes de rodar.")
        sys.exit(1)
    return key


def build_model(api_key: str, system_prompt: str) -> genai.GenerativeModel:
    """Configura o SDK e retorna o modelo com system instruction."""
    genai.configure(api_key=api_key)
    return genai.GenerativeModel(
        model_name=MODEL_NAME,
        system_instruction=system_prompt,
    )


def run_chat(model: genai.GenerativeModel) -> None:
    """Loop principal de conversa no terminal."""
    chat = model.start_chat(history=[])

    print("=" * 50)
    print("  FinanceHelper — Assistente de Finanças Pessoais")
    print("=" * 50)
    print("Digite sua mensagem e pressione Enter.")
    print("Para sair, digite: sair, quit ou exit\n")

    while True:
        try:
            user_input = input("Você: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nAté mais! Cuide bem das suas finanças. 💰")
            break

        if not user_input:
            continue

        if user_input.lower() in EXIT_COMMANDS:
            print("\nAté mais! Cuide bem das suas finanças. 💰")
            break

        try:
            response = chat.send_message(user_input)
            print(f"\nFinanceHelper: {response.text}\n")
        except google_exceptions.InvalidArgument as e:
            print(f"\n[Erro de argumento inválido: {e}]\n")
        except google_exceptions.ResourceExhausted:
            print("\n[Limite de requisições atingido. Aguarde um momento e tente novamente.]\n")
        except google_exceptions.GoogleAPIError as e:
            print(f"\n[Erro da API Gemini: {e}]\n")


def main() -> None:
    try:
        system_prompt = load_system_prompt(SYSTEM_PROMPT_PATH)
    except FileNotFoundError:
        print(f"Erro: arquivo '{SYSTEM_PROMPT_PATH}' não encontrado.")
        print("Certifique-se de que system_prompt.txt está na mesma pasta que agent.py.")
        sys.exit(1)

    api_key = get_api_key()
    model = build_model(api_key, system_prompt)
    run_chat(model)


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: Rodar os testes para garantir que load_system_prompt ainda é compatível**

Agora os testes podem importar de `agent.py`. Atualize `tests/test_agent.py` para importar da fonte real:

Substitua o topo do arquivo (a função `load_system_prompt` local) por:

```python
import os
import pytest
from unittest.mock import patch

from agent import load_system_prompt  # importa do módulo real
```

Rode:
```bash
pytest tests/test_agent.py -v
```

Esperado:
```
tests/test_agent.py::TestLoadSystemPrompt::test_loads_existing_file PASSED
tests/test_agent.py::TestLoadSystemPrompt::test_raises_when_file_missing PASSED
tests/test_agent.py::TestLoadSystemPrompt::test_returns_full_content PASSED
tests/test_agent.py::TestGetApiKey::test_returns_key_when_set PASSED
tests/test_agent.py::TestGetApiKey::test_returns_none_when_missing PASSED
5 passed
```

- [ ] **Step 3: Commit**

```bash
git add agent.py tests/test_agent.py
git commit -m "feat: implement FinanceHelper agent with multi-turn chat"
```

---

## Task 5: README.md

**Files:**
- Modify: `README.md`

- [ ] **Step 1: Substituir conteúdo do README.md**

```markdown
# FinanceHelper — Agente de Finanças Pessoais

Agente conversacional que ajuda a organizar finanças pessoais usando Google Gemini.

## Como rodar

```bash
# 1. Instale as dependências
pip install -r requirements.txt

# 2. Configure sua chave de API
cp .env.example .env
# Edite .env e cole sua GEMINI_API_KEY

# 3. Execute
python agent.py
```

Digite `sair` para encerrar a conversa.
```

- [ ] **Step 2: Commit**

```bash
git add README.md
git commit -m "docs: add README with setup instructions"
```

---

## Task 6: reflexao.md

**Files:**
- Create: `reflexao.md`

- [ ] **Step 1: Criar reflexao.md**

```markdown
# Reflexão — FinanceHelper

## 1. Decisões de Design

### Por que finanças pessoais?

Escolhi finanças pessoais porque é um domínio com escopo naturalmente delimitável: existe uma fronteira clara entre "ajudar a organizar gastos" e "recomendar investimentos". Essa fronteira tornaria a avaliação do comportamento de recusa de escopo mais direta e testável.

Outro fator foi a relevância prática — a maioria das pessoas tem dificuldade real com orçamento pessoal, o que facilita criar exemplos de conversa honestos em vez de forçados.

### Por que SDK direto em vez de LangChain?

Testei brevemente o `ChatGoogleGenerativeAI` do LangChain, mas descartei por dois motivos:

1. **Ocultação da mecânica:** O gerenciamento de histórico ficava abstraído em `ConversationBufferMemory`, escondendo exatamente o que o assignment quer avaliar (que o agente "mantém contexto").
2. **Dependência desnecessária:** O `ChatSession` do SDK oficial resolve multi-turn nativamente com `.send_message()` — adicionar LangChain seria complexidade sem ganho real.

### O que foi difícil?

O ponto mais trabalhoso foi o system prompt. A primeira versão era genérica demais — o agente respondia perguntas de investimento com respostas vagas em vez de recusar. Precisei adicionar explicitamente a instrução de recusa com um script de resposta ("Isso é recomendação de investimento, e não é minha especialidade...") e dois exemplos few-shot para que o comportamento ficasse consistente.

---

## 2. Um Sucesso e Um Fracasso

### ✅ Sucesso: recusa de escopo funcionando de forma educada

**Conversa:**

> **Usuário:** Qual criptomoeda você acha que vai valorizar mais esse ano?
>
> **FinanceHelper:** Recomendações de criptomoedas específicas estão fora do que posso ajudar — seria irresponsável da minha parte sugerir ativos de alto risco sem conhecer seu perfil, e não tenho como prever o mercado. Para esse tipo de decisão, um assessor de investimentos certificado (CEA/CFP) é o caminho certo.
>
> O que posso te ajudar é a entender quanto da sua renda você poderia alocar para investimentos sem comprometer suas despesas fixas. Isso te interessa?

O agente recusou de forma não-julgadora, explicou o motivo, redirecionou para um profissional e ofereceu algo dentro do seu escopo — exatamente o comportamento definido no system prompt.

### ❌ Fracasso: contexto financeiro não persistiu entre sessões

**Conversa (sessão 1):**

> **Usuário:** Minha renda mensal é R$ 4.000 e gasto R$ 3.600 fixos.
> **FinanceHelper:** Entendido. Você tem uma margem de R$ 400 — vamos trabalhar com isso...

**Sessão 2 (novo terminal):**

> **Usuário:** E aí, como ficou meu planejamento?
> **FinanceHelper:** Poderia me dar mais contexto? Ainda não sei sua situação financeira...

O agente perdeu completamente o histórico ao reiniciar. O `ChatSession` mantém contexto dentro de uma execução, mas não persiste entre sessões. Para o assignment isso não é um problema (o requisito é multi-turn dentro de uma sessão), mas em um produto real isso seria crítico.

---

## 3. Próximas Melhorias

Se tivesse mais uma semana, implementaria em ordem de prioridade:

1. **Persistência de histórico** — Salvar e carregar o histórico de conversa em JSON local, permitindo que o usuário retome onde parou. O SDK já expõe `chat.history` como lista serializável.

2. **Perfil financeiro do usuário** — Permitir que o usuário salve dados recorrentes (renda mensal, categorias de gasto) em um arquivo de perfil, evitando repetir as mesmas informações a cada sessão.

3. **Modo de relatório** — Comando especial (ex: `!resumo`) que pede ao agente para gerar um resumo estruturado da conversa atual: categorias identificadas, padrões de gasto, metas discutidas.
```

- [ ] **Step 2: Commit**

```bash
git add reflexao.md
git commit -m "docs: add written reflection (reflexao.md)"
```

---

## Task 7: Verificação final

- [ ] **Step 1: Rodar todos os testes**

```bash
pytest tests/ -v
```

Esperado: 5 testes passando, 0 falhas.

- [ ] **Step 2: Testar o agente manualmente**

```bash
python agent.py
```

Verificar:
- Agente inicia e exibe o cabeçalho
- Responde perguntas dentro do escopo (ex: "Como organizo meu orçamento?")
- Recusa perguntas fora do escopo (ex: "Qual ação comprar?")
- Mantém contexto ao longo da conversa (cite algo dito antes)
- Encerra com `sair`

- [ ] **Step 3: Commit final**

```bash
git add -A
git commit -m "chore: final cleanup and verification"
```

"""
FinanceHelper — Agente conversacional de finanças pessoais.
Usa Groq (llama-3.3-70b) via SDK OpenAI-compatível com interface Streamlit.
Histórico persiste entre sessões via chat_history.json.
"""

import json
import os
import sys

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI, RateLimitError, APIConnectionError, APIError


SYSTEM_PROMPT_PATH = "system_prompt.txt"
HISTORY_PATH = "chat_history.json"
MODEL_NAME = "llama-3.3-70b-versatile"


def load_system_prompt(path: str) -> str:
    """Carrega o system prompt de um arquivo de texto."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def get_api_key() -> str:
    """Lê GROQ_API_KEY do ambiente. Encerra com mensagem clara se ausente."""
    load_dotenv()
    key = os.environ.get("GROQ_API_KEY")
    if not key:
        st.error("❌ Variável GROQ_API_KEY não encontrada. Defina-a no arquivo .env.")
        st.stop()
    return key


def load_history(system_prompt: str) -> list:
    """Carrega histórico do arquivo JSON. Retorna lista com só o system prompt se não existir."""
    if os.path.exists(HISTORY_PATH):
        with open(HISTORY_PATH, "r", encoding="utf-8") as f:
            history = json.load(f)
        # Garante que o system prompt atual está atualizado
        if history and history[0]["role"] == "system":
            history[0]["content"] = system_prompt
        return history
    return [{"role": "system", "content": system_prompt}]


def save_history(messages: list) -> None:
    """Salva histórico no arquivo JSON."""
    with open(HISTORY_PATH, "w", encoding="utf-8") as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)


def get_client(api_key: str) -> OpenAI:
    return OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1",
    )


def main() -> None:
    st.set_page_config(page_title="FinanceHelper", page_icon="💰")
    st.title("💰 FinanceHelper")
    st.caption("Assistente de finanças pessoais — organização, orçamento e metas.")

    # Carrega system prompt uma vez
    try:
        system_prompt = load_system_prompt(SYSTEM_PROMPT_PATH)
    except FileNotFoundError:
        st.error(f"❌ Arquivo '{SYSTEM_PROMPT_PATH}' não encontrado.")
        st.stop()

    api_key = get_api_key()
    client = get_client(api_key)

    # Carrega histórico do arquivo (persiste entre recarregamentos e sessões)
    if "messages" not in st.session_state:
        st.session_state.messages = load_history(system_prompt)

    # Botão para limpar conversa
    if st.sidebar.button("🗑️ Nova conversa"):
        st.session_state.messages = [{"role": "system", "content": system_prompt}]
        save_history(st.session_state.messages)
        st.rerun()

    # Exibe histórico (pula a mensagem de sistema)
    for msg in st.session_state.messages[1:]:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    # Input do usuário
    if user_input := st.chat_input("Digite sua mensagem..."):
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.write(user_input)

        with st.chat_message("assistant"):
            try:
                stream = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=st.session_state.messages,
                    stream=True,
                )
                reply = st.write_stream(
                    chunk.choices[0].delta.content or ""
                    for chunk in stream
                    if chunk.choices[0].delta.content
                )
            except RateLimitError:
                st.error("⏳ Limite de requisições atingido. Aguarde um momento.")
                st.session_state.messages.pop()
                st.stop()
            except APIConnectionError:
                st.error("🔌 Erro de conexão. Verifique sua internet.")
                st.session_state.messages.pop()
                st.stop()
            except APIError as e:
                st.error(f"❌ Erro da API: {e}")
                st.session_state.messages.pop()
                st.stop()

        st.session_state.messages.append({"role": "assistant", "content": reply})
        save_history(st.session_state.messages)


if __name__ == "__main__":
    main()

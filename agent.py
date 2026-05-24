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

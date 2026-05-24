"""
FinanceHelper — Agente conversacional de finanças pessoais.
Usa OpenAI GPT via SDK oficial com histórico multi-turn.
"""

import os
import sys

from dotenv import load_dotenv
from openai import OpenAI, APIError, RateLimitError, APIConnectionError


SYSTEM_PROMPT_PATH = "system_prompt.txt"
MODEL_NAME = "llama-3.3-70b-versatile"
EXIT_COMMANDS = {"quit", "exit", "sair"}


def load_system_prompt(path: str) -> str:
    """Carrega o system prompt de um arquivo de texto."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def get_api_key() -> str:
    """Lê GROQ_API_KEY do ambiente. Encerra com mensagem clara se ausente."""
    load_dotenv()
    key = os.environ.get("GROQ_API_KEY")
    if not key:
        print("Erro: variável de ambiente GROQ_API_KEY não encontrada.")
        print("Defina-a no arquivo .env ou exporte no terminal antes de rodar.")
        sys.exit(1)
    return key


def run_chat(client: OpenAI, system_prompt: str) -> None:
    """Loop principal de conversa no terminal."""
    messages = [{"role": "system", "content": system_prompt}]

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

        messages.append({"role": "user", "content": user_input})

        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=messages,
            )
            reply = response.choices[0].message.content
            messages.append({"role": "assistant", "content": reply})
            print(f"\nFinanceHelper: {reply}\n")
        except RateLimitError as e:
            print(f"\n[Erro de cota/limite: {e}]\n")
            messages.pop()  # remove a mensagem do usuário que não foi respondida
        except APIConnectionError:
            print("\n[Erro de conexão. Verifique sua internet e tente novamente.]\n")
            messages.pop()
        except APIError as e:
            print(f"\n[Erro da API OpenAI: {e}]\n")
            messages.pop()


def main() -> None:
    try:
        system_prompt = load_system_prompt(SYSTEM_PROMPT_PATH)
    except FileNotFoundError:
        print(f"Erro: arquivo '{SYSTEM_PROMPT_PATH}' não encontrado.")
        print("Certifique-se de que system_prompt.txt está na mesma pasta que agent.py.")
        sys.exit(1)

    api_key = get_api_key()
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1",
    )
    run_chat(client, system_prompt)


if __name__ == "__main__":
    main()

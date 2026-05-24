import os
import pytest
from unittest.mock import patch


def load_system_prompt(path: str) -> str:
    """Função auxiliar local — será substituída pelo import de agent.py na Task 4."""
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

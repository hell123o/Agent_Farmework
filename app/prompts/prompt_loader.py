from pathlib import Path


class PromptLoader:

    @staticmethod
    def load(name: str) -> str:
        path = Path("prompts") / f"{name}.md"
        return path.read_text(encoding="utf-8")
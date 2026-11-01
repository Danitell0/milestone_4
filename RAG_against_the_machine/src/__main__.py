import sys
import fire

from src.cli import Commands
from src.errors import RAGError


if __name__ == "__main__":
    try:
        fire.Fire(Commands)
    except RAGError as e:
        sys.exit(f"Error: {e}")

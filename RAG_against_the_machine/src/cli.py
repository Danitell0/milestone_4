from pathlib import Path

from src.errors import RAGError

# Config section --------------------
MODEL: str = "Qwen/Qwen3-0.6B"

MAX_CHUNK_SIZE: int = 2000
DEFAULT_PROCESSED_PATH: str = "data/processed"
RAW_PATH: str = "data/raw"


class Commands:
    def index(self, max_chunk_size: int = MAX_CHUNK_SIZE,
              raw_path: str = RAW_PATH,
              processed_path: str = DEFAULT_PROCESSED_PATH) -> None:
        if type(max_chunk_size) is not int:
            raise RAGError(f"'{max_chunk_size}': max_chunk_size should"
                           f" be an integer.")
        elif max_chunk_size <= 0:
            raise RAGError(f"'{max_chunk_size}': max_chunk_size should be"
                           f" a positive value.")
        elif max_chunk_size > MAX_CHUNK_SIZE:
            raise RAGError(f"'{max_chunk_size}': max_chunk_size can't be"
                           f" bigger than '{MAX_CHUNK_SIZE}'.")
        if not Path(raw_path).is_dir():
            raise RAGError(f"'{raw_path}': Not found or is not a directory.")

    def search() -> None:
        ...

    def search_dataset() -> None:
        ...

    def answer() -> None:
        ...

    def answer_dataset() -> None:
        ...

    def evaluate() -> None:
        ...

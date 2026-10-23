from abc import ABC, abstractmethod
import os


class Engine(ABC):
    @abstractmethod
    def get(self, key: str) -> str | None:
        pass

    @abstractmethod
    def set(self, key: str, value: str) -> None:
        pass


class KevlarAppendOnlyEngine(Engine):

    def __init__(self, filename) -> None:
        self.filename = filename
        if not os.path.exists(filename):
            open(self.filename, "w").close()

    def set(self, key: str, value: str):
        with open(self.filename, "a") as f:
            f.write(f"{key} | {value}\n")

    def get(self, key) -> str | None:
        with open(self.filename, "r") as f:
            for line in f:
                k, v = line.strip().split("|", 1)
                if k == key:
                    return v
        return None

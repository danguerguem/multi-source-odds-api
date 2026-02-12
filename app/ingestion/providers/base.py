from abc import ABC, abstractmethod

class Provider(ABC):
    name: str

    @abstractmethod
    def fetch(self) -> dict:
        """Retorna dados crus da fonte."""
        raise NotImplementedError

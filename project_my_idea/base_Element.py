from abc import ABC, abstractmethod  # how make class abstract


class BaseElement(ABC):
    position: tuple[float, float]

    def __init__(self, position) -> None:
        super().__init__()
        self.position = position

    @abstractmethod
    def draw(self, draw):
        pass

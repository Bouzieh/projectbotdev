from PIL import ImageFont

from base_Element import BaseElement
from constant import FONT_COLOR


class TextElement(BaseElement):
    text: str
    font: ImageFont.FreeTypeFont
    color: str

    def __init__(
        self, position: tuple[float, float], text: str, font: ImageFont.FreeTypeFont
    ) -> None:
        super().__init__(position)
        self.text = text
        self.font = font
        self.color = FONT_COLOR

    def draw(self, draw):
        draw.text(
            self.position, self.text, font=self.font, fill=self.color, anchor="mm"
        )

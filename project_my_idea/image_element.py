from PIL import Image
from PIL.ImageDraw import ImageDraw

from base_Element import BaseElement


class ImageElement(BaseElement):
    path: str
    size: tuple[int, int]

    def __init__(
        self, path: str, position: tuple[float, float], size: tuple[int, int]
    ) -> None:
        super().__init__(position)
        self.size = size
        self.path = path

    def draw(self, draw: ImageDraw):
        parent_img = draw._image
        child_img = Image.open(self.path).convert("RGBA")
        child_img = child_img.resize(self.size)
        parent_img.paste(
            child_img, (int(self.position[0]), int(self.position[1])), child_img
        )


# @dataclass
# class ImageElement(BaseElement):
#     path: str
#     position: tuple[int, int]
#     size: tuple[int, int]
#
#     def draw(self, draw):
#         canvas = draw._image
#
#         img = Image.open(self.path).convert("RGBA")
#         img = img.resize(self.size)
#
#         canvas.paste(
#             img,
#             self.position,
#             img
#         )

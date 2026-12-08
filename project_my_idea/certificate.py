from PIL import Image, ImageDraw

from base_Element import BaseElement
from new_image import NewImage


class Certificate:
    image: Image.Image
    elements: list[BaseElement]

    def __init__(self, image: NewImage):
        self.image = image.img
        self.elements = []

    def add(self, element: BaseElement):
        self.elements.append(element)
        return self

    def render(self):
        draw = ImageDraw.Draw(self.image)

        for element in self.elements:
            element.draw(draw)

        return self.image

    def save(self, path):
        self.render().save(path)

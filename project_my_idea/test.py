from PIL import ImageFont

from certificate import Certificate
from constant import (
    HEIGHT_CERTIFICATE_SIZE,
    MID_SCREEN_X,
    MID_SCREEN_Y,
    NAME_FONT_TYPE,
)
from image_element import ImageElement
from new_image import NewImage
from text_element import TextElement


def main():
    new_img = NewImage()
    cert_fic = Certificate(new_img)
    cert_fic.add(
        TextElement(
            (MID_SCREEN_X, (HEIGHT_CERTIFICATE_SIZE * 0.040322581)),
            "Huseen Bouxieh",
            NAME_FONT_TYPE,
        )
    )
    cert_fic.add(
        ImageElement(
            "/home/nalokun/workspace/project_my_idea/cref.jpg",
            (MID_SCREEN_X - 14, MID_SCREEN_Y - 14),
            (800, 800),
        )
    )
    cert_fic.save("test.jpg")


if __name__ == "__main__":
    main()

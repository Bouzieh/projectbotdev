from PIL import Image, ImageDraw

from constant import (
    BACK_GROUND_COLOR,
    HEIGHT_CERTIFICATE_SIZE,
    MODE_COLORS,
    WIDTH_CERTIFICATE_SIZE,
)


class NewImage:
    def __init__(
        self,
        mode=MODE_COLORS,
        width=WIDTH_CERTIFICATE_SIZE,
        height=HEIGHT_CERTIFICATE_SIZE,
        background_color=BACK_GROUND_COLOR,
    ) -> None:

        self.img = Image.new(
            mode,
            (
                width,
                height,
            ),
            background_color,
        )

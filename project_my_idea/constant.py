# this stander for any CERTIFICATE after seatch at google
from PIL import ImageFont

WIDTH_CERTIFICATE_SIZE = 3508
HEIGHT_CERTIFICATE_SIZE = 2480
CERTIFICATE_TITLE_SIZE = 150
NAME_SIZE = 120
DESCRIPTION_SIZE = 80
HISTORY_SIZE = 65
#########################################################
MID_SCREEN_X = WIDTH_CERTIFICATE_SIZE // 2
MID_SCREEN_Y = HEIGHT_CERTIFICATE_SIZE // 2
TITLE_FONT_TYPE = ImageFont.truetype("fonts/Kenia-Regular.ttf", CERTIFICATE_TITLE_SIZE)
NAME_FONT_TYPE = ImageFont.truetype("fonts/Kenia-Regular.ttf", NAME_SIZE)
DESCRIPTION_FONT_TYPE = ImageFont.truetype("fonts/Kenia-Regular.ttf", DESCRIPTION_SIZE)
HISTORY_FONT_TYPE = ImageFont.truetype("fonts/Kenia-Regular.ttf", HISTORY_SIZE)
#########################################################
# colors
MODE_COLORS = "RGB"
BACK_GROUND_COLOR = "#FFF8E7"
FONT_COLOR = "#252525"

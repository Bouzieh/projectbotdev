import cv2

img = cv2.imread("test.jpg")


def get_coordinates(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(f"X: {x}, Y: {y}")


cv2.imshow("My Photo", img)
cv2.setMouseCallback("My Photo", get_coordinates)

cv2.waitKey(0)
cv2.destroyAllWindows()

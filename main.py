import cv2
import matplotlib.pyplot as plt

img = cv2.imread('CR_7.jpg')

rect_height = 100
rect_width = 200

    # cv2.rectangle(
    #     img,
    #     (100, 200),
    #     (100 + rect_width, 200 + rect_height),
    #     (255, 0, 0),
    #     3
    # )

    # cv2.circle(
    #     img,
    #     (100, 200),
    #     100,
    #     (255, 0, 0),
    #     10
    # )

    # cv2.putText(
    #     img,
    #     'CR7 The GOAT SUII!!',
    #     (25,259),
    #     cv2.FONT_HERSHEY_SIMPLEX,
    #     1,
    #     (255, 255, 0),
    #     1
    # )

cv2.arrowedLine(
    img,
    (42, 92),
    (153, 155),
    (255, 255, 255),
    5
)

plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.show()
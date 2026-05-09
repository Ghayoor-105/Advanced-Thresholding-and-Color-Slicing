import cv2
import numpy as np

img = cv2.imread("input.jpg")

lower = np.array([0, 0, 100])
upper = np.array([100, 100, 255])

mask = cv2.inRange(img, lower, upper)
result = cv2.bitwise_and(img, img, mask=mask)

cv2.imshow("Original", img)
cv2.imshow("Color Sliced (Red)", result)
cv2.waitKey(0)
cv2.destroyAllWindows()

import cv2
import numpy as np

img = cv2.imread("input.jpg", 0)

thresh1 = 85
thresh2 = 170

multi = np.zeros_like(img)
multi[img <= thresh1] = 85
multi[(img > thresh1) & (img <= thresh2)] = 170
multi[img > thresh2] = 255

cv2.imshow("Original", img)
cv2.imshow("Multi-level Thresholding", multi)
cv2.waitKey(0)
cv2.destroyAllWindows()

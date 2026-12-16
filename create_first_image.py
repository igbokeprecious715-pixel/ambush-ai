import cv2
import numpy as np

# Create a blank black image
image = np.zeros((500, 800, 3), dtype=np.uint8)

# Project title
cv2.putText(image, "AMBUSH-AI",
            (220, 220),
            cv2.FONT_HERSHEY_SIMPLEX,
            2, (255, 255, 255), 3)

# Original subtitle
cv2.putText(image, "Our First Computer Vision Image",
            (100, 290),
            cv2.FONT_HERSHEY_SIMPLEX,
            1, (255, 255, 255), 2)

# Save using the ORIGINAL filename
cv2.imwrite("ambush_first_image.png", image)

print("First image successfully recreated!")
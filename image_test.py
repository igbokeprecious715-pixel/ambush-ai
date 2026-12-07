import cv2
import numpy as np

# Create a blank white image
image = np.ones((500, 700, 3), dtype=np.uint8) * 255

# Add a title
cv2.putText(
    image,
    "AMBUSH-AI",
    (220, 60),
    cv2.FONT_HERSHEY_SIMPLEX,
    1.5,
    (0, 0, 0),
    3
)

# Draw a blue rectangle
cv2.rectangle(image, (100, 120), (300, 320), (255, 0, 0), -1)

# Draw a green circle
cv2.circle(image, (500, 220), 90, (0, 255, 0), -1)

# Add a description
cv2.putText(
    image,
    "Our First Computer Vision Image",
    (100, 420),

# Save the image
cv2.imwrite("ambush_first_image.png", image)

print("Image created successfully!")
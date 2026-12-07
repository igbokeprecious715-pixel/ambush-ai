import cv2
import numpy as np

# Load original image
image = cv2.imread("ambush_first_image.png")

if image is None:
    print("Error: Image not found!")

else:
    # Create artificial image noise
    noise = np.random.normal(0, 25, image.shape)

    noisy_image = cv2.add(
        image,
        noise.astype(np.int16),
        dtype=cv2.CV_8U
    )

    # Apply Gaussian filtering
    gaussian = cv2.GaussianBlur(
        noisy_image, (5, 5), 0
    )

    # Apply Median filtering
    median = cv2.medianBlur(noisy_image, 5)

    # Save processed images
    cv2.imwrite("ambush_noisy.png", noisy_image)
    cv2.imwrite("ambush_gaussian.png", gaussian)
    cv2.imwrite("ambush_median.png", median)

    # Display results
    cv2.imshow("Original Image", image)
    cv2.imshow("Noisy Image", noisy_image)
    cv2.imshow("Gaussian Filter", gaussian)
    cv2.imshow("Median Filter", median)

    print("Noise reduction successful!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
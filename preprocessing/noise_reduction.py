import cv2

# Load the noisy image
image = cv2.imread("ambush_noisy.png")

if image is None:
    print("Error: Noisy image could not be loaded!")

else:
    # 1. Gaussian Noise Reduction
    gaussian = cv2.GaussianBlur(image, (5, 5), 0)

    # 2. Median Noise Reduction
    median = cv2.medianBlur(image, 5)

    # 3. Bilateral Noise Reduction
    bilateral = cv2.bilateralFilter(image, 9, 75, 75)

    # Save processed images
    cv2.imwrite("ambush_gaussian.png", gaussian)
    cv2.imwrite("ambush_median.png", median)
    cv2.imwrite("ambush_bilateral.png", bilateral)

    # Display results
    cv2.imshow("Original Noisy Image", image)
    cv2.imshow("Gaussian Filtering", gaussian)
    cv2.imshow("Median Filtering", median)
    cv2.imshow("Bilateral Filtering", bilateral)

    print("Noise reduction completed successfully!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
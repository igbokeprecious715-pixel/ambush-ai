import cv2

# Load the original image
image = cv2.imread("ambush_first_image.png")

if image is None:
    print("Error: Image could not be loaded.")

else:
    # Convert to grayscale
    grayscale = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Apply Gaussian blur
    blurred = cv2.GaussianBlur(grayscale, (5, 5), 0)

    # Perform threshold segmentation
    _, segmented = cv2.threshold(
        blurred, 127, 255, cv2.THRESH_BINARY
    )

    # Save segmented image
    cv2.imwrite("ambush_segmented.png", segmented)

    print("Image segmentation completed successfully!")
    print("Segmented image saved successfully!")

    # Display results
    cv2.imshow("Original Image", image)
    cv2.imshow("Segmented Image", segmented)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
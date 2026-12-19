import cv2

# Load the image
image = cv2.imread("ambush_first_image.png")

if image is None:
    print("Error: Image could not be loaded.")

else:
    # Convert to grayscale
    grayscale = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Apply thresholding
    _, binary = cv2.threshold(
        grayscale, 127, 255, cv2.THRESH_BINARY
    )

    # Detect contours
    contours, hierarchy = cv2.findContours(
        binary,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # Draw detected contours
    result = image.copy()

    cv2.drawContours(
        result, contours, -1, (0, 255, 0), 2
    )

    # Save result
    cv2.imwrite("ambush_contours.png", result)

    print("Number of contours detected:", len(contours))
    print("Contour detection completed successfully!")

    cv2.imshow("Detected Contours", result)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
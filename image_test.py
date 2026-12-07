import cv2

# Load original image
image = cv2.imread("ambush_first_image.png")

if image is None:
    print("Error: Image not found!")

else:
    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Apply thresholding
    _, segmented = cv2.threshold(
        gray, 180, 255, cv2.THRESH_BINARY_INV
    )

    # Find object contours
    contours, hierarchy = cv2.findContours(
        segmented,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # Create a copy for drawing
    result = image.copy()

    # Detect and measure objects
    object_count = 0

    for contour in contours:

        area = cv2.contourArea(contour)

        if area > 1000:

            object_count += 1

            # Draw contour
            cv2.drawContours(
                result, [contour], -1, (0, 0, 255), 2
            )

            # Get bounding rectangle
            x, y, w, h = cv2.boundingRect(contour)

            cv2.rectangle(
                result, (x, y), (x + w, y + h),
                (255, 0, 0), 2
            )

            print("Object area:", area, "pixels")

    print("Objects detected:", object_count)

    # Display result
    cv2.imshow("Original Image", image)
    cv2.imshow("Contour Detection", result)

    # Save result
    cv2.imwrite("ambush_contours.png", result)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
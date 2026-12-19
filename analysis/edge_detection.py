import cv2

# Load the test image
image = cv2.imread("ambush_first_image.png")

if image is None:
    print("Error: Image could not be loaded.")

else:
    # Convert image to grayscale
    grayscale = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Apply Gaussian blur
    blurred = cv2.GaussianBlur(grayscale, (5, 5), 0)

    # Perform Canny edge detection
    edges = cv2.Canny(blurred, 50, 150)

    # Save the result
    cv2.imwrite("ambush_edges.png", edges)

    # Display the result
    cv2.imshow("Original Image", image)
    cv2.imshow("Detected Edges", edges)

    print("Edge detection completed successfully!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
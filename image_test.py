import cv2

# Load original image
image = cv2.imread("ambush_first_image.png")

if image is None:
    print("Error: Image not found!")

else:
    # Rotate image 90 degrees clockwise
    rotated = cv2.rotate(
        image, cv2.ROTATE_90_CLOCKWISE
    )

    # Flip image horizontally
    horizontal = cv2.flip(image, 1)

    # Flip image vertically
    vertical = cv2.flip(image, 0)

    # Save transformed images
    cv2.imwrite("ambush_rotated.png", rotated)
    cv2.imwrite("ambush_horizontal.png", horizontal)
    cv2.imwrite("ambush_vertical.png", vertical)

    # Display results
    cv2.imshow("Original Image", image)
    cv2.imshow("Rotated Image", rotated)
    cv2.imshow("Horizontal Flip", horizontal)
    cv2.imshow("Vertical Flip", vertical)

    print("Image transformations successful!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
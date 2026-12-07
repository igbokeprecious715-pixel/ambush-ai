import cv2

# Load original image
image = cv2.imread("ambush_first_image.png")

if image is None:
    print("Error: Image not found!")

else:
    # Increase brightness and contrast
    enhanced = cv2.convertScaleAbs(image, alpha=1.5, beta=40)

    # Save enhanced image
    cv2.imwrite("ambush_enhanced.png", enhanced)

    # Display both images
    cv2.imshow("Original Image", image)
    cv2.imshow("Enhanced Image", enhanced)

    print("Image enhancement successful!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
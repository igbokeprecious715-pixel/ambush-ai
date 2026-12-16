import cv2
import os

def preprocess_image(image_path):

    # 1. Load original image
    image = cv2.imread(image_path)

    if image is None:
        print("Error: Image could not be loaded.")
        return None

    # 2. Resize image
    resized = cv2.resize(image, (800, 600))

    # 3. Noise reduction
    denoised = cv2.bilateralFilter(
        resized, 9, 75, 75
    )

    # 4. Convert to grayscale
    grayscale = cv2.cvtColor(
        denoised, cv2.COLOR_BGR2GRAY
    )

    # 5. Image enhancement using CLAHE
    clahe = cv2.createCLAHE(
        clipLimit=2.0,
        tileGridSize=(8, 8)
    )

    enhanced = clahe.apply(grayscale)

    # 6. Save processed images
    os.makedirs("processed", exist_ok=True)

    cv2.imwrite("processed/resized.png", resized)
    cv2.imwrite("processed/denoised.png", denoised)
    cv2.imwrite("processed/grayscale.png", grayscale)
    cv2.imwrite("processed/enhanced.png", enhanced)

    print("Image preprocessing completed successfully!")

    return enhanced


# Test the preprocessing module
if __name__ == "__main__":

    result = preprocess_image("ambush_first_image.png")

    if result is not None:
        cv2.imshow("Preprocessed Image", result)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
# =================================
# AMBUSH-AI PROJECT
# Main Program
# =================================

import cv2
from preprocessing.preprocessing import preprocess_image

print("================================")
print("       WELCOME TO AMBUSH-AI")
print("================================")

project = "AI-Assisted Burn and Wound Assessment"
developer = "mechatronics engineering "

print("Project:", project)
print("Department:", developer)
print("System Status: Initialising...")

print("AMBUSH-AI development has started!")

# Run image preprocessing
print("\nStarting image preprocessing...")

processed_image = preprocess_image("ambush_first_image.png")

if processed_image is not None:
    cv2.imshow("AMBUSH-AI Processed Image", processed_image)

    print("Preprocessing pipeline completed!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Preprocessing failed.")
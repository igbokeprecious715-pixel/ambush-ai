# AMBUSH-AI

### AI-Assisted Burn and Wound Assessment

AMBUSH-AI is a developing computer vision and artificial intelligence project focused on exploring image-processing techniques for burn and wound assessment.

The project is being developed as an affordable student engineering prototype using Python and open-source computer vision tools.

## Project Objectives

- Explore computer vision techniques for wound-image analysis.
- Develop image preprocessing methods.
- Investigate image segmentation and feature extraction.
- Explore the potential application of AI in assisting wound assessment.

## Technologies Used

- Python
- OpenCV
- NumPy
- Visual Studio Code
- Git and GitHub

## Current Development Progress

The following components have been implemented and tested using synthetic images:

- Initial image creation.
- Image rotation and flipping.
- Gaussian noise reduction.
- Median noise reduction.
- Bilateral noise reduction.
- Image resizing.
- Grayscale conversion.
- Contrast enhancement using CLAHE.
- Canny edge detection.
- Contour detection.
- Threshold-based image segmentation.

## Project Structure

```text
ambush-ai/
│
├── main.py
├── create_first_image.py
├── image_test.py
├── noise_reduction.py
├── preprocessing.py
├── edge_detection.py
├── contour_detection.py
├── image_segmentation.py
│
├── processed/
│
└── README.md
```

## Installation

1. Install Python.
2. Install the required libraries:

```bash
pip install opencv-python numpy
```

3. Clone the repository:

```bash
git clone https://github.com/igbokeprecious715-pixel/ambush-ai.git
```

4. Enter the project directory:

```bash
cd ambush-ai
```

5. Run the main program:

```bash
python main.py
```

## Future Development

- Improved image segmentation techniques.
- Wound-region identification.
- Feature extraction and analysis.
- Exploration of suitable wound-image datasets.
- Development of AI-assisted assessment capabilities.
- Integration of explainable AI techniques.

## Important Notice

AMBUSH-AI is currently an experimental student prototype. Its image-processing functions have not been clinically validated and must not be used to diagnose or determine the severity of burns or wounds.

## Developer

TAL THRUSKY

**Project:** AMBUSH-AI  
**Status:** Under Development

from paddleocr import PaddleOCR, draw_ocr
import numpy as np
import cv2
import matplotlib.pyplot as plt

# Initialize PaddleOCR
ocr = PaddleOCR(use_angle_cls=True, lang='en')


# Function to extract text from image
def extract_text_from_image(image_path):
    # Perform OCR
    result = ocr.ocr(image_path)

    # Extract text from results
    extracted_text = []
    for line in result:
        if isinstance(line, list) and len(line) > 1:
            text = line[1][0]  # The recognized text is in the second element of each line
            extracted_text.append(text)

    return extracted_text

# Example usage
img_path = 'img/PXL_20231115_092653874.jpg'
text_in_image = extract_text_from_image(img_path)

print("Text found in the image:\n")
for text in text_in_image:
    print(text)
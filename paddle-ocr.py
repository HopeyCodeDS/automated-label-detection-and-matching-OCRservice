from paddleocr import PaddleOCR
import cv2

# Initialize PaddleOCR
ocr = PaddleOCR(use_angle_cls=True, lang='en')

# Path to the image file
image_path = 'img/20180828_094757.jpg'

# Read the image
image = cv2.imread(image_path)

# Perform OCR on the image
result = ocr.ocr(image, cls=True)

# Extract text from the result
extracted_text = []
for line in result:
    for word in line:
        text = word[1][0]  # Extracted text
        extracted_text.append(text)

# Join the extracted text into a single string
extracted_text_str = '\n'.join(extracted_text)

# Save the extracted text to a text file
output_text_file = 'extracted_text.txt2'
with open(output_text_file, 'w') as file:
    file.write(extracted_text_str)

print(f"Extracted text has been saved to {output_text_file}")
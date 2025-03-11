import numpy as np
from fastapi import FastAPI, File, UploadFile, HTTPException
from paddleocr import PaddleOCR
import uvicorn
import io
import traceback
from PIL import Image

# Initialize FastAPI
app = FastAPI()

# Initialize PaddleOCR
ocr = PaddleOCR(use_angle_cls=True, lang='en')

@app.post("/ocr")
async def perform_ocr(file: UploadFile = File(...)):
    try:
        print(f"Received file: {file.filename}")  # Log file name

        # Read the file into memory
        image_bytes = await file.read()
        print(f"File size: {len(image_bytes)} bytes")  # Log file size

        # Open image and convert it to numpy array
        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        print("Image successfully loaded")  # Log success

        # Convert to numpy array
        image_np = np.array(image)
        print("Converted image to numpy array")  # Log conversion

        # Perform OCR
        print("Starting OCR...")
        result = ocr.ocr(image_np, cls=True)
        print(f"OCR result: {result}")  # Log OCR result

        # Extract text
        extracted_text = [word[1][0] for line in result for word in line]
        print(f"Extracted text: {extracted_text}")  # Log extracted text

        return {"text": extracted_text}

    except Exception as e:
        print("ERROR OCCURRED:")
        traceback.print_exc()  # Print full error traceback
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

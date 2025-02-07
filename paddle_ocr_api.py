from fastapi import FastAPI, File, UploadFile
from paddleocr import PaddleOCR
import uvicorn

# Initialize FastAPI
app = FastAPI()

# Initialize PaddleOCR
ocr = PaddleOCR(use_angle_cls=True, lang='en')

@app.post("/ocr")
async def perform_ocr(file: UploadFile = File(...)):
    # Save the uploaded file temporarily
    image_path = "img/DSCN5878.jpg"
    with open(image_path, "wb") as buffer:
        buffer.write(await file.read())

    # Perform OCR on the image
    result = ocr.ocr(image_path, cls=True)
    extracted_text = [word[1][0] for line in result for word in line]

    # Return the extracted text as a JSON response
    return {"text": extracted_text}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
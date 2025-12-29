# OCR Microservice

<div align="center">
  
![Python](https://img.shields.io/badge/Python-3.9-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=FastAPI&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-14-blue?logo=postgresql)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Azure](https://img.shields.io/badge/Azure-0078D4?style=for-the-badge&logo=microsoft-azure&logoColor=white)
![GitLab CI](https://img.shields.io/badge/GitLab%20CI-CD/CI-FF6B35?style=for-the-badge&logo=gitlab&logoColor=white)

</div>

## Overview
The OCR Microservice is a lightweight, FastAPI-based application that extracts text from images using PaddleOCR. It is containerized using Docker and can be deployed on Azure or any cloud environment. The service is designed to process label images, extract text, and return the extracted content in a structured format.

## Features
- FastAPI-based RESTful API
- PaddleOCR-powered text recognition (PP-OCRv3 model)
- Supports English language text extraction
- Dockerized for easy deployment
- Health check endpoint for monitoring

## API Endpoints
### 1. Perform OCR
**Endpoint:** `POST /ocr`

**Description:** Processes an uploaded image and extracts text using OCR.

**Example Request:**
- **Form Data:**
  - `file`: Image file (JPG, PNG, etc.)

**Example Response:**
```json
{
  "text": ["Extracted text line 1", "Extracted text line 2"]
}
```

### 2. Health Check
**Endpoint:** `GET /health`

**Description:** Checks if the service is running.

**Response:**
```json
{
  "status": "healthy"
}
```

## Installation & Setup
### Prerequisites
- Python 3.9+
- Docker (for containerized deployment)

### Running Locally
1. Clone the repository:
   ```sh
   git clone https://github.com/HopeyCodeDS/automated-label-detection-and-matching-OCRservice.git
   cd automated-label-detection-and-matching-OCRservice
   ```
2. Create a virtual environment and activate it:
   ```sh
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
3. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```
3. Run the FastAPI application:
   ```sh
   uvicorn ocr-api:app --host 0.0.0.0 --port 8000
   ```
4. Test the API using Postman or cURL:
   ```sh
   curl -X 'POST' \
     'http://127.0.0.1:8000/ocr' \
     -F 'file=@sample_image.png'
   ```

### Running with Docker
1. Build the Docker image:
   ```sh
   docker build -t ocr-microservice .
   ```
2. Run the container:
   ```sh
   docker run -p 8000:8000 ocr-microservice
   ```

### Deploying on Azure
During this project, the microservice was dockerized and hosted on Azure Container App with a private azure account via the Azure CLI.

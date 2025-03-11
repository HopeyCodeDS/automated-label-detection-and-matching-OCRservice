# Use an official Python runtime as the base image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Install system dependencies and Python packages
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    libgomp1 \
    && pip install --no-cache-dir -r requirements.txt \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Copy the application code
COPY ocr-api.py .

# Expose port 8000 (used by FastAPI/Uvicorn)
EXPOSE 8000

# Run the application
CMD ["uvicorn", "ocr-api:app", "--host", "0.0.0.0", "--port", "8000"]
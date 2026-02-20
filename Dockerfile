# Anime AI — Docker Image for NESA
FROM python:3.11-slim

WORKDIR /anime-ai

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY system_prompt.txt .
COPY app/ ./app/

# Expose port
EXPOSE 8000

# Start the API server
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

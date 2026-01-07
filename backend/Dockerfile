FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Pre-train/Load model during build to fail fast if errors
# We create a simple script or just import the model to trigger training
RUN python -c "from app.model import SpamClassifier; SpamClassifier().load_model()"

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

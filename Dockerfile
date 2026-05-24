FROM python:3.11-slim

WORKDIR /app

# Install system dependencies if any are needed (e.g. build-essential, curl)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/apt-lists/*

# Install dependencies first (layer-cached unless requirements.txt changes)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app.py .
COPY index.html .
COPY .env .

# Inject default PORT (e.g. Cloud Run standard)
ENV PORT=5000
EXPOSE 5000

# Gunicorn WSGI runner for Flask (2 sync workers is standard for single core)
CMD exec gunicorn \
    --bind :$PORT \
    --workers 2 \
    --timeout 60 \
    --access-logfile - \
    app:app

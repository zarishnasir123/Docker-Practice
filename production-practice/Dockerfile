# 1. Use a small base image with a fixed version, not "latest"
FROM python:3.12-slim

WORKDIR /app

# 2. Install packages before copying the code, so code changes build fast
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# 3. Don't run the app as root
RUN useradd --create-home appuser
USER appuser

EXPOSE 8000

# 4. Let Docker check that the app still responds
HEALTHCHECK --interval=10s --timeout=3s --retries=3 \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health')"]

# 5. Use a production server instead of Flask's development server
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "app:app"]

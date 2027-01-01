# FROM python:3.12-slim

# WORKDIR /app

# COPY app.py .

# COPY config/ ./config/

# CMD ["python", "app.py"]

# FROM python:3.12-slim

# WORKDIR /app

# RUN pip install requests

# COPY app.py .

# CMD ["python", "app.py"]

FROM python:3.12-slim

WORKDIR /app

COPY app.py .

ENTRYPOINT ["python", "app.py"]

CMD ["development"]
ARG PYTHON_VERSION=3.12

FROM python:${PYTHON_VERSION}-slim

WORKDIR /app

RUN pip install flask

COPY app.py .

ENV APP_ENV=development

EXPOSE 8000

CMD ["python", "app.py"]
import os

from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return {
        "message": "Production practice is running",
        "environment": os.getenv("APP_ENV"),
    }


# Docker calls this page to check that the app still responds
@app.route("/health")
def health():
    return {"status": "ok"}

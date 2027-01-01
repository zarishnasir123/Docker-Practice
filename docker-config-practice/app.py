# from flask import Flask

# app = Flask(__name__)

# @app.route("/")
# def home():
#     return {"message": "Backend running"}

# app.run(host="0.0.0.0", port=8000)


from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return {
        "message": "Backend running",
        "environment": os.getenv("APP_ENV")
    }

app.run(host="0.0.0.0", port=8000)
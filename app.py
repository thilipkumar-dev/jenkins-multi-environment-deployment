import os
from flask import Flask, jsonify
from dotenv import load_dotenv

environment = os.getenv("APP_ENV", "development")
env_file = f"config/{environment}.env"
load_dotenv(env_file, override=True)

app = Flask(__name__)

APP_NAME = os.getenv("APP_NAME")
APP_ENV = os.getenv("APP_ENV")
APP_VERSION = os.getenv("APP_VERSION")
DEBUG = os.getenv("DEBUG", "False").lower() == "true"


@app.route("/")
def home():
    return jsonify({
        "message": "Multi-Environment Deployment Successful",
        "application": APP_NAME,
        "environment": APP_ENV,
        "version": APP_VERSION,
        "debug": DEBUG
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "environment": APP_ENV
    })


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="127.0.0.1", port=port, debug=DEBUG)

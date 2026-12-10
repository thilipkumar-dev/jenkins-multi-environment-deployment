from flask import Flask, jsonify
import os

app = Flask(__name__)

APP_NAME = "Jenkins Multi Environment Deployment"
APP_ENV = os.getenv("APP_ENV", "development")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")


@app.route("/")
def home():
    return jsonify({
        "application": APP_NAME,
        "environment": APP_ENV,
        "version": APP_VERSION,
        "status": "Running successfully"
    })


@app.route("/health")
def health():
    return jsonify({
        "health": "UP",
        "environment": APP_ENV,
        "version": APP_VERSION
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)

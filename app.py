
from flask import Flask, jsonify
import os
import socket

app = Flask(__name__)

APP_NAME = os.getenv("APP_NAME", "production-eks-demo")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")


@app.route("/")
def home():
    return jsonify({
        "message": "Hello! Production EKS Platform is running.",
        "application": APP_NAME,
        "version": APP_VERSION,
        "hostname": socket.gethostname()
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200


@app.route("/ready")
def ready():
    return jsonify({
        "status": "ready"
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)


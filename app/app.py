from flask import Flask, jsonify
import socket
import os

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "application": "CLOUDGUARD",
        "message": "Cloud Infrastructure Monitoring System",
        "status": "Running"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "hostname": socket.gethostname()
    }), 200

@app.route("/ready")
def readiness():
    return jsonify({
        "status": "ready"
    }), 200

@app.route("/info")
def info():
    return jsonify({
        "application": "CLOUDGUARD",
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "hostname": socket.gethostname()
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

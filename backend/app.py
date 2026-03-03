from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime
import random
import os

app = Flask(__name__)

# Enable CORS for all routes
CORS(app)

audit_logs = []


@app.route("/", methods=["GET"])
def health_check():
    return jsonify({"message": "Backend running successfully"})


@app.route("/submit-w9", methods=["POST"])
def submit_w9():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid JSON"}), 400

    name = data.get("name")
    email = data.get("email")
    tax_id = data.get("tax_id")

    if not name or not email or not tax_id:
        return jsonify({"error": "Missing required fields"}), 400

    status = random.choice(["pending", "success", "failed"])
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    audit_logs.append({
        "name": name,
        "email": email,
        "status": status,
        "timestamp": timestamp
    })

    return jsonify({
        "status": status,
        "timestamp": timestamp
    })


@app.route("/admin/logs", methods=["GET"])
def view_logs():
    return jsonify(audit_logs)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
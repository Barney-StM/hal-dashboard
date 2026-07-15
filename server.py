#!/usr/bin/env python3

import json
import subprocess
from pathlib import Path

from flask import Flask, jsonify, send_from_directory

BASE_DIR = Path(__file__).resolve().parent
COLLECTOR = BASE_DIR / "collect.py"
STATIC_DIR = BASE_DIR / "static"

app = Flask(__name__, static_folder=str(STATIC_DIR))


@app.get("/api/status")
def api_status():
    try:
        result = subprocess.run(
            [str(COLLECTOR)],
            check=True,
            capture_output=True,
            text=True,
            timeout=5,
        )
        return jsonify(json.loads(result.stdout))
    except subprocess.TimeoutExpired:
        return jsonify({"error": "Sensor collection timed out"}), 504
    except (subprocess.CalledProcessError, json.JSONDecodeError) as exc:
        return jsonify({"error": f"Sensor collection failed: {exc}"}), 500


@app.get("/")
def dashboard():
    return send_from_directory(STATIC_DIR, "index.html")


@app.get("/<path:path>")
def static_files(path: str):
    return send_from_directory(STATIC_DIR, path)


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=8765,
        debug=False,
    )

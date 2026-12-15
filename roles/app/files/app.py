from flask import Flask, jsonify
import os
import psycopg2

app = Flask(__name__)

@app.route("/")
def home():
    return "Three-Tier Application Deployed Successfully!"

@app.route("/health")
def health():
    try:
        conn = psycopg2.connect(
            host=os.environ["DB_HOST"],
            database=os.environ["DB_NAME"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            connect_timeout=5
        )
        conn.close()

        return jsonify(
            status="healthy",
            database="connected"
        )
    except Exception:
        return jsonify(
            status="unhealthy",
            database="disconnected"
        ), 503

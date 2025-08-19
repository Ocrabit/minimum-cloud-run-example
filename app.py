# app.py
from flask import Flask
import os

app = Flask(__name__)

@app.get("/hello_cloudrun")
def hello():
    return ("oh hi there n8n", 200, {"Content-Type": "text/plain"})

if __name__ == "__main__":
    # Cloud Run sets $PORT; default to 8080 locally
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
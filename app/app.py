from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return {
        "message": "Production GitOps Platform is running",
        "version": os.getenv("APP_VERSION", "1.0")
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
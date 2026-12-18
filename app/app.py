from flask import Flask, jsonify

app = Flask(__name__)

password = "supersecret123"  # TEST: hardcoded password, pipeline should fail


@app.get("/")
def home():
    return jsonify(message="Secure CI/CD demo app", status="ok")


@app.get("/health")
def health():
    return jsonify(status="healthy")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080)

from flask import Flask, jsonify

# NOSONAR: read-only JSON API with GET routes only, no forms or state changes, so CSRF protection is not needed
app = Flask(__name__)  # NOSONAR


@app.get("/")
def home():
    return jsonify(message="Secure CI/CD demo app", status="ok")


@app.get("/health")
def health():
    return jsonify(status="healthy")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080)

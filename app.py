from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello! My DevOps EKS CI/CD Project is running successfully!"

@app.route("/health")
def health():
    return "Application Healthy", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

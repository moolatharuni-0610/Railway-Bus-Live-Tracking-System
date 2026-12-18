"""Flask entry point for Hyderabad Transit Live demo."""
from flask import Flask, render_template

app = Flask(__name__)

@app.get("/")
def home():
    """Render the transit dashboard."""
    return render_template("index.html")

@app.get("/health")
def health():
    """Simple health-check endpoint."""
    return {"status": "ok", "application": "Hyderabad Transit Live"}

if __name__ == "__main__":
    # Debug mode is useful for local development only.
    app.run(host="127.0.0.1", port=5000, debug=True)

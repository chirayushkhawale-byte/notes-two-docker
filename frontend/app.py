from flask import Flask, render_template, request, redirect, url_for
import requests
import os

app = Flask(__name__)
BACKEND_URL = os.getenv("BACKEND_URL", "http://backend:8000/notes")

@app.route("/")
def index():
    try:
        resp = requests.get(BACKEND_URL, timeout=5)
        notes = resp.json() if resp.status_code == 200 else []
    except requests.exceptions.RequestException:
        notes = []
    return render_template("index.html", notes=notes)

@app.route("/add", methods=["POST"])
def add_note():
    title = request.form.get("title", "").strip()
    content = request.form.get("content", "").strip()
    if title and content:
        requests.post(BACKEND_URL, json={"title": title, "content": content}, timeout=5)
    return redirect(url_for("index"))

@app.route("/delete/<int:note_id>", methods=["POST"])
def delete_note(note_id):
    requests.delete(f"{BACKEND_URL}/{note_id}", timeout=5)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

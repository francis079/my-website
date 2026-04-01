
import json
import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

PROJECTS_FILE = 'projects.json'

def load_projects():
    if os.path.exists(PROJECTS_FILE):
        with open(PROJECTS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_projects(projects):
    with open(PROJECTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(projects, f, indent=2)


@app.route("/")
def home():
    projects = load_projects()
    return render_template("index.html", projects=projects)


@app.route("/projects", methods=["GET", "POST"])
def projects():
    projects = load_projects()
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        link = request.form.get("link", "").strip()
        if title and description:
            projects.append({"title": title, "description": description, "link": link})
            save_projects(projects)
        return redirect(url_for("projects"))
    return render_template("projects.html", projects=projects)
@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
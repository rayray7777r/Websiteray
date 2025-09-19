import json
import os
from datetime import datetime
from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, session, url_for
from markupsafe import Markup, escape

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)
POSTS_FILE = DATA_DIR / "posts.json"

SITE_TITLE = os.environ.get("BLOG_TITLE", "Starlit Logbook")
ADMIN_PASSWORD = os.environ.get("BLOG_ADMIN_PASSWORD", "changeme")

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("BLOG_SECRET_KEY", "retro-secret-key")


def load_posts():
    if not POSTS_FILE.exists():
        return []
    try:
        with POSTS_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
    except json.JSONDecodeError:
        pass
    return []


def save_posts(posts):
    with POSTS_FILE.open("w", encoding="utf-8") as f:
        json.dump(posts, f, indent=2, ensure_ascii=False)


@app.template_filter("nl2br")
def nl2br(value):
    if not value:
        return ""
    escaped = escape(value)
    return Markup("<br>".join(escaped.splitlines()))


@app.template_filter("nice_date")
def nice_date(value):
    if not value:
        return ""
    try:
        value = value.rstrip("Z")
        if value.endswith("+00:00"):
            value = value[:-6]
        dt = datetime.fromisoformat(value)
        return dt.strftime("%B %d, %Y %H:%M UTC")
    except ValueError:
        return value


@app.context_processor
def inject_globals():
    return {
        "site_title": SITE_TITLE,
        "admin_logged_in": session.get("logged_in", False),
        "default_password": ADMIN_PASSWORD == "changeme",
    }


@app.route("/")
def index():
    posts = load_posts()
    posts.sort(key=lambda p: p.get("created_at", ""), reverse=True)
    return render_template("index.html", posts=posts)


@app.route("/admin", methods=["GET", "POST"])
def admin():
    if not session.get("logged_in"):
        error = None
        if request.method == "POST":
            password = request.form.get("password", "")
            if password == ADMIN_PASSWORD:
                session["logged_in"] = True
                flash("Access granted. Welcome back to the command deck.", "success")
                return redirect(url_for("admin"))
            error = "Incorrect password."
        return render_template("login.html", error=error)

    error = None
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        if not title or not content:
            error = "Title and content are both required."
        else:
            posts = load_posts()
            posts.append(
                {
                    "title": title,
                    "content": content,
                    "created_at": datetime.utcnow().replace(microsecond=0).isoformat() + "Z",
                }
            )
            save_posts(posts)
            flash("Post transmitted to the void.", "success")
            return redirect(url_for("admin"))
    posts = load_posts()
    posts.sort(key=lambda p: p.get("created_at", ""), reverse=True)
    return render_template("admin.html", posts=posts, error=error)


@app.route("/logout")
def logout():
    session.pop("logged_in", None)
    flash("Logged out.", "info")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)

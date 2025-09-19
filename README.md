# Websiteray

Retro-inspired personal blog with a starry night aesthetic.

## Features

- Dark, early-2000s vibe with pixelated stars and scanline overlay.
- Public visitors can read posts only; publishing requires admin access.
- Simple admin panel to publish posts directly from your VPS.
- Posts stored in a flat JSON file (`data/posts.json`) for easy backups and manual editing if needed.

## Getting started

1. **Install dependencies**

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Set environment variables** (recommended)

   ```bash
   export BLOG_ADMIN_PASSWORD="choose-a-strong-password"
   export BLOG_SECRET_KEY="a-long-random-string"
   # Optional custom site title
   export BLOG_TITLE="My Retro Blog"
   ```

   If `BLOG_ADMIN_PASSWORD` is left unset, the app falls back to `changeme` and a warning banner is shown in the UI.

3. **Run the server**

   ```bash
   python app.py
   ```

   The blog will be available at `http://localhost:5000/`.

## Publishing posts

1. Visit `http://localhost:5000/admin` (or your deployed VPS domain).
2. Enter the admin password to unlock the control room.
3. Fill in the title and content fields, then hit **Publish**.
4. Posts are appended to `data/posts.json` and immediately visible on the homepage.

Content supports basic line breaks; no complex formatting is required.

## Data storage

All posts live in `data/posts.json`. To back up or migrate, copy this file. You can also seed the blog by editing the file manually while the server is stopped.

## Deployment notes

- Reverse proxy the Flask app with a process manager such as `gunicorn` + `systemd` or `supervisor` for production use.
- Ensure the `data/` directory is writable by the application user.
- Rotate the admin password regularly and store it securely (e.g., environment variable or secrets manager).

Enjoy broadcasting into the retro void! ✨

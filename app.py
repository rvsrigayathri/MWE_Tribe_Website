"""
Main Flask application for the MWE Tribe website.

Run locally with:
    python app.py
"""

from datetime import datetime

from flask import Flask, render_template

from content import COPY, NAV_LINKS, SITE

# Create the Flask app instance.
# Naming it `app` also lets production servers (gunicorn, Vercel) find it directly.
app = Flask(__name__)


@app.route("/")
def home():
    """Render the single scrolling landing page using content from content.py."""
    return render_template(
        "index.html",
        site=SITE,
        nav_links=NAV_LINKS,
        copy=COPY,
        current_year=datetime.now().year,
    )


if __name__ == "__main__":
    # Debug mode is turned off for Phase 6 (Deploy).
    # For local live-reloading during development, run: flask --app app run --debug
    app.run(debug=False)

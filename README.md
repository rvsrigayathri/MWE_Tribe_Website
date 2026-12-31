# MWE Tribe Website

**Aware. Empower. Transform.**

A supportive community website for women and girls built with Python, Flask, Jinja templates, plain CSS variables, and minimal vanilla JavaScript (mobile navigation menu only).

No database is required — the **Join the Tribe** button opens a Google Form once configured.

---

## Project structure

```text
mwe-tribe/
├── app.py                  # Flask entry point (exports `app`)
├── content.py              # All page text, links, and placeholders
├── requirements.txt        # Python dependencies (Flask, gunicorn)
├── guide.md                # Original build guide
├── templates/
│   ├── base.html           # Shared HTML head, fonts, favicon, OG tags
│   ├── index.html          # Single scrolling landing page
│   └── sections/           # One template per section
│       ├── header.html
│       ├── hero.html
│       ├── about.html
│       ├── what_we_do.html
│       ├── initiatives.html
│       ├── experiences.html
│       ├── join.html
│       └── contact.html
└── static/
    ├── css/styles.css      # Design tokens & mobile-first styles
    ├── js/main.js          # Mobile menu toggle only
    └── images/
        ├── favicon.svg
        └── og-preview.png
```

---

## Run locally

1. **Create and activate a virtual environment** (if `.venv` does not already exist):

   **Windows (PowerShell):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the site:**
   - Standard run (`debug=False`, matching production):
     ```bash
     python app.py
     ```
   - Development run with auto-reload:
     ```bash
     flask --app app run --debug
     ```

4. Open `http://127.0.0.1:5000` in your browser.

---

## Updating content (replacing placeholders)

All copy and links live in `content.py` — you do not need to edit HTML templates to update text.

Items still awaiting client approval are marked with `[PLACEHOLDER]` (and automatically styled with a subtle dashed highlight until replaced):

- [ ] **Logo:** Place an SVG or high-resolution PNG inside `static/images/` and set `SITE["logo_path"]` (for example, `"images/logo.svg"`).
- [ ] **Approved copy:** Review and finalize the draft headline, intro, mission, vision, who we are, founder's story, What We Do, and Initiatives descriptions.
- [ ] **Google Form link:** Replace `SITE["join_url"]` with the full `https://...` Google Form URL. Every Join button automatically switches to a working external link (`rel="noopener"`).
- [ ] **Contact email:** Replace `COPY["contact"]["email"]` with the real email address (automatically becomes a `mailto:` link).
- [ ] **Social links:** Add `{"label": "Instagram", "url": "https://..."}` entries to `COPY["contact"]["social_links"]`.
- [ ] **Testimonials & photos:** Add approved entries to `COPY["experiences"]["testimonials"]` (hidden while empty) and compressed `.webp` files with `alt` text to `static/images/` and `COPY["experiences"]["photos"]`. Only publish member photos with permission (a parent's or guardian's consent for girls under 18).

---

## Deployment

### Vercel (auto-deploy from GitHub)
1. Push changes to the `main` branch of `https://github.com/rvsrigayathri/MWE_Tribe_Website`.
2. Vercel automatically detects `app.py` (which exports `app`) and `requirements.txt` and redeploys the project under `rvsrigayathris-projects`.

### Gunicorn (VPS, Render, Railway, etc.)
Production command:
```bash
gunicorn app:app
```

---

## Launch checklist (from `guide.md`)
- [ ] All seven sections work on phone (`360px`), tablet (`768px`), and desktop (`1280px`)
- [ ] Every Join button opens the real Google Form
- [ ] No `[PLACEHOLDER]` text remains on the live site
- [ ] Client has approved the text, design, and image permissions

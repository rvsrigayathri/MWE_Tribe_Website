# MWE Tribe Website: Build Guide

## 1. Project brief
MWE Tribe is a supportive community for women and girls.
Tagline: **Aware. Empower. Transform.**

A visitor should, in this order:
1. Understand what MWE Tribe is.
2. Understand how it helps women.
3. Feel connected to its purpose.
4. Feel encouraged to join.

It should feel like a community, not a corporate site.

## 2. Rules for the agent
- Build one phase at a time. Stop after each phase and wait for review.
- Never invent testimonials, member names, statistics, contact details or social links. Use clearly marked `[PLACEHOLDER]` text.
- Mobile first. Check layouts at 360px, 768px and 1280px.
- Keep the code simple and commented. The developer is building full stack skills.
- Add no libraries or features beyond this guide without asking.

## 3. Tech stack
- Python with Flask and Jinja templates
- Plain CSS with variables, and a little vanilla JavaScript (mobile menu only)
- Page content in `content.py`, so text can change without editing HTML
- No database. "Join the Tribe" opens a Google Form

```
mwe-tribe/
├── app.py
├── content.py
├── requirements.txt
├── templates/
│   ├── base.html
│   ├── index.html
│   └── sections/       (one file per section)
└── static/
    ├── css/styles.css
    ├── js/main.js
    └── images/
```

## 4. Design system

| Token | Value | Use |
|---|---|---|
| `--plum` | `#4A2545` | headings, buttons, footer |
| `--ink` | `#2E2430` | body text |
| `--mist` | `#FBF7F8` | page background |
| `--blush` | `#F3DDE1` | alternate sections |
| `--sage` | `#C9D8C5` | initiative and habit areas |
| `--marigold` | `#E9A83A` | small accents only, never text |

- **Fonts (Google Fonts):** Young Serif for headings, Figtree for body. Body at least 17px, lines under 75 characters.
- **Signature element:** three soft overlapping circles for Aware, Empower and Transform. Use them in the hero, and do not repeat the motif everywhere.
- **Style:** generous spacing, gentle rounded shapes, no heavy shadows, no floral clutter.
- **Motion:** minimal. Respect `prefers-reduced-motion`.

## 5. Page structure
A single scrolling page with a sticky header: logo, section links and a Join button. On mobile, links collapse into a menu.

| # | Section | Content and layout |
|---|---|---|
| 1 | Home | Logo, tagline, headline, short description, Join button |
| 2 | About Us | Who we are, mission, vision, why we started |
| 3 | What We Do | Healthy Habit Formation, Monthly Connects (2 sessions a month), Community Space |
| 4 | Initiatives | Awareness campaigns, community activities, habit challenges, discussions and speaker sessions |
| 5 | Experiences | Feedback, testimonials, photo gallery |
| 6 | Join the Tribe | Warm invitation and Google Form button |
| 7 | Contact | Email, social links, footer |

## 6. Draft copy (needs the client's approval)
- **Headline:** You don't have to grow alone.
- **Intro:** MWE Tribe is a community for women and girls to learn, share and build healthier habits together.
- **Mission (draft):** To help women and girls become more aware, feel empowered and make lasting changes with each other's support.
- **Vision (draft):** A world where every woman and girl has a space to belong and grow.
- **Why we started:** `[PLACEHOLDER: founder's story]`
- **Join section:** Come as you are. There's a place for you in the Tribe.

## 7. Quality requirements
- Semantic HTML, one `h1`, alt text on every meaningful image
- Keyboard navigation with visible focus, and readable colour contrast
- Compressed images (WebP), lazy loaded below the hero
- Page title, meta description, favicon and social preview image
- External links open safely (`rel="noopener"`)
- Photos of members only with permission (a parent's or guardian's for girls under 18)

## 8. Build phases
1. **Setup:** Flask app, folders, base template, CSS tokens.
2. **Header and Home:** navigation, mobile menu, hero.
3. **About, What We Do, Initiatives.**
4. **Experiences, Join, Contact.** Hide testimonials if none are supplied.
5. **Polish:** responsive and accessibility checks, image optimisation.
6. **Deploy:** add `gunicorn`, turn debug off, write a README with run and deploy steps.

## 9. Needed from the client
- [ ] Logo (SVG or high-resolution PNG)
- [ ] Approved mission, vision and founder's story
- [ ] Google Form link
- [ ] Contact email and social links
- [ ] Testimonials and photos, with permission to publish
- [ ] Domain name and hosting budget

## 10. Done when
- All seven sections work on phone and desktop
- Every Join button opens the form
- No placeholders remain on the live site
- The client has approved the text and design

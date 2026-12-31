"""
Site content for MWE Tribe.

Keeping all text and links in this file lets you update copy later
without editing HTML templates.

IMPORTANT: Any value marked with [PLACEHOLDER] is awaiting client approval
or real details (see guide.md, Section 9).
"""

SITE = {
    "name": "MWE Tribe",
    "tagline": "Aware. Empower. Transform.",
    "meta_title": "MWE Tribe — Aware. Empower. Transform.",
    "meta_description": (
        "MWE Tribe is a supportive community for women and girls to learn, "
        "share, and build healthier habits together."
    ),
    # Replace with the real Google Form URL once supplied by the client.
    "join_url": "[PLACEHOLDER: Google Form link]",
    # Brand logo assets inside static/images/
    "logo_path": "images/mwe-mark.png",
    "logo_full_path": "images/mwe-logo.png",
}

# Navigation links for the sticky header (built in Phase 2).
NAV_LINKS = [
    {"label": "About", "href": "#about"},
    {"label": "What We Do", "href": "#what-we-do"},
    {"label": "Initiatives", "href": "#initiatives"},
    {"label": "Experiences", "href": "#experiences"},
    {"label": "Contact", "href": "#contact"},
]

# Draft copy from guide.md, Section 6 (awaiting client approval).
COPY = {
    "hero": {
        "headline": "You don't have to grow alone.",
        "intro": (
            "MWE Tribe is a community for women and girls to learn, share "
            "and build healthier habits together."
        ),
        "cta_label": "Join the Tribe",
    },
    "about": {
        "heading": "About Us",
        "who_we_are": "[PLACEHOLDER: Who we are]",
        "mission": (
            "To help women and girls become more aware, feel empowered and "
            "make lasting changes with each other's support."
        ),
        "vision": (
            "A world where every woman and girl has a space to belong and grow."
        ),
        "story": "[PLACEHOLDER: founder's story]",
    },
    "what_we_do": {
        "heading": "What We Do",
        "items": [
            {
                "title": "Healthy Habit Formation",
                "description": "[PLACEHOLDER: Details about healthy habit formation]",
            },
            {
                "title": "Monthly Connects",
                "meta": "2 sessions a month",
                "description": "[PLACEHOLDER: Details about 2 sessions a month]",
            },
            {
                "title": "Community Space",
                "description": "[PLACEHOLDER: Details about the community space]",
            },
        ],
    },
    "initiatives": {
        "heading": "Initiatives",
        "items": [
            {
                "title": "Awareness Campaigns",
                "description": "[PLACEHOLDER: Awareness campaigns description]",
            },
            {
                "title": "Community Activities",
                "description": "[PLACEHOLDER: Community activities description]",
            },
            {
                "title": "Habit Challenges",
                "description": "[PLACEHOLDER: Habit challenges description]",
            },
            {
                "title": "Discussions & Speaker Sessions",
                "description": "[PLACEHOLDER: Discussions and speaker sessions description]",
            },
        ],
    },
    "experiences": {
        "heading": "Experiences",
        # Keep empty until real testimonials and photos with permission are supplied.
        # When empty, the testimonials block stays hidden (guide.md Phase 4).
        "testimonials": [],
        "photos": [],
    },
    "join": {
        "heading": "Join the Tribe",
        "body": "Come as you are. There's a place for you in the Tribe.",
        "cta_label": "Join the Tribe",
    },
    "contact": {
        "heading": "Contact",
        "email": "[PLACEHOLDER: contact email]",
        "social_links": [
            # Add real links once supplied, e.g.:
            # {"label": "Instagram", "url": "https://..."},
        ],
    },
}

#!/usr/bin/env python3
"""
Generate a restrained, editorial SVG identity system for
Janeiro Hurley's GitHub profile.

Art direction:
- Typographic and information-led.
- Deliberately restrained and human.
- No gradients, glows, orbit graphics, animated cursors,
  glassmorphism, decorative blobs or fake product logos.
"""

from pathlib import Path
from xml.sax.saxutils import escape


# ============================================================
# CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parent

# If this script is inside scripts/ or tools/,
# generate assets in the parent directory.
if ROOT.name.lower() in ("scripts", "tools"):
    OUT = ROOT.parent / "assets"
else:
    OUT = ROOT / "assets"

OUT.mkdir(parents=True, exist_ok=True)


# ============================================================
# COLOR SYSTEM
# ============================================================

THEMES = {
    "dark": {
        "bg": "#17191C",
        "panel": "#1E2125",
        "line": "#3A3E43",
        "ink": "#F0EEE8",
        "muted": "#A7A69F",
        "accent": "#9BB7FF",
        "accent2": "#D58A68",
        "quiet": "#747A82",
    },

    "light": {
        "bg": "#F2F0EA",
        "panel": "#E9E6DE",
        "line": "#C9C6BD",
        "ink": "#202226",
        "muted": "#62645F",
        "accent": "#244FAD",
        "accent2": "#A34E32",
        "quiet": "#898A84",
    },
}


SANS = "Arial, Helvetica, sans-serif"
MONO = "'Courier New', Courier, monospace"


# ============================================================
# SVG CORE
# ============================================================

def svg_document(width, height, title, description, body):
    """
    Create a complete, accessible SVG document.
    """

    return f'''<svg xmlns="http://www.w3.org/2000/svg"
 width="{width}"
 height="{height}"
 viewBox="0 0 {width} {height}"
 role="img"
 aria-labelledby="title desc">

<title id="title">{escape(title)}</title>
<desc id="desc">{escape(description)}</desc>

{body}

</svg>'''


def save(filename, content):
    """
    Save an SVG file in the assets directory.
    """

    path = OUT / filename

    path.write_text(
        content,
        encoding="utf-8"
    )

    return path


# ============================================================
# HERO / PROFILE BANNER
# ============================================================

def hero(t):

    body = f'''
<rect width="1200" height="320" fill="{t["bg"]}"/>

<path d="M48 38H1152"
      stroke="{t["line"]}"
      stroke-width="1"/>

<text x="50" y="70"
      fill="{t["muted"]}"
      font-family="{MONO}"
      font-size="12"
      letter-spacing="2">
INDEPENDENT SOFTWARE ENGINEERING / BURUNDI
</text>

<text x="48" y="151"
      fill="{t["ink"]}"
      font-family="{SANS}"
      font-size="62"
      font-weight="700"
      letter-spacing="-2">
JANEIRO HURLEY
</text>

<text x="51" y="190"
      fill="{t["accent"]}"
      font-family="{MONO}"
      font-size="16"
      letter-spacing="2">
SOFTWARE ENGINEER
</text>

<text x="51" y="225"
      fill="{t["muted"]}"
      font-family="{SANS}"
      font-size="17">
I build web, mobile and real-time products —
</text>

<text x="51" y="250"
      fill="{t["muted"]}"
      font-family="{SANS}"
      font-size="17">
from application architecture to production infrastructure.
</text>

<text x="51" y="287"
      fill="{t["quiet"]}"
      font-family="{MONO}"
      font-size="12">
FULL-STACK / DISTRIBUTED SYSTEMS / MOBILE / INFRASTRUCTURE
</text>

<!-- System architecture sketch -->

<path d="M790 91H1128M790 91V265M1128 91V265"
      fill="none"
      stroke="{t["line"]}"
      stroke-width="1"/>

<text x="790" y="75"
      fill="{t["quiet"]}"
      font-family="{MONO}"
      font-size="11"
      letter-spacing="1.5">
SYSTEMS I WORK ON
</text>

<rect x="824" y="112"
      width="270"
      height="43"
      fill="{t["panel"]}"
      stroke="{t["line"]}"/>

<text x="842" y="139"
      fill="{t["ink"]}"
      font-family="{MONO}"
      font-size="13">
01 / APPLICATIONS
</text>

<path d="M959 155V178M951 171L959 179L967 171"
      fill="none"
      stroke="{t["accent"]}"
      stroke-width="1.5"/>

<rect x="824" y="181"
      width="270"
      height="43"
      fill="{t["panel"]}"
      stroke="{t["line"]}"/>

<text x="842" y="208"
      fill="{t["ink"]}"
      font-family="{MONO}"
      font-size="13">
02 / SERVICES &amp; DATA
</text>

<path d="M959 224V247M951 240L959 248L967 240"
      fill="none"
      stroke="{t["accent"]}"
      stroke-width="1.5"/>

<rect x="824" y="250"
      width="270"
      height="28"
      fill="{t["accent"]}"/>

<text x="842" y="269"
      fill="{t["bg"]}"
      font-family="{MONO}"
      font-size="11"
      font-weight="700">
03 / PRODUCTION
</text>

<path d="M48 305H1152"
      stroke="{t["line"]}"
      stroke-width="1"/>
'''

    return svg_document(
        1200,
        320,
        "Janeiro Hurley — Software Engineer",
        "A concise introduction to Janeiro Hurley's software engineering work.",
        body
    )


# ============================================================
# ENGINEERING SPECIALIZATIONS
# ============================================================

SPECIALIZATIONS = [

    (
        "01",
        "Backend engineering",
        "Django / DRF / Node.js",
        "APIs, domain logic, data and access control"
    ),

    (
        "02",
        "Frontend engineering",
        "React / TypeScript / Vite",
        "Product interfaces and application workflows"
    ),

    (
        "03",
        "Mobile development",
        "Flutter / Dart / Android",
        "Cross-platform apps with native-feeling UX"
    ),

    (
        "04",
        "Real-time systems",
        "Centrifugo / LiveKit / Colyseus",
        "Messaging, presence, calls and multiplayer"
    ),

    (
        "05",
        "Infrastructure",
        "Linux / Docker / Nginx",
        "Self-hosted services and production delivery"
    ),

    (
        "06",
        "Developer tooling",
        "TypeScript / Python / AI agents",
        "Automation, libraries and engineering tools"
    ),

]


def specializations(t):

    parts = [

        f'<rect width="1200" height="330" fill="{t["bg"]}"/>',

        f'''
<text x="0" y="25"
      fill="{t["muted"]}"
      font-family="{MONO}"
      font-size="12"
      letter-spacing="2">
ENGINEERING PRACTICE
</text>
''',

        f'<path d="M0 42H1200" stroke="{t["line"]}"/>'

    ]

    for i, (num, title, stack, detail) in enumerate(
        SPECIALIZATIONS
    ):

        col = i % 3
        row = i // 3

        x = col * 408
        y = 62 + row * 132

        parts.append(f'''
<g transform="translate({x} {y})">

<text x="0" y="16"
      fill="{t["accent2"]}"
      font-family="{MONO}"
      font-size="12">
{num}
</text>

<text x="38" y="17"
      fill="{t["ink"]}"
      font-family="{SANS}"
      font-size="19"
      font-weight="700">
{escape(title)}
</text>

<text x="38" y="47"
      fill="{t["accent"]}"
      font-family="{MONO}"
      font-size="12">
{escape(stack)}
</text>

<text x="38" y="75"
      fill="{t["muted"]}"
      font-family="{SANS}"
      font-size="13">
{escape(detail)}
</text>

<path d="M0 96H370"
      stroke="{t["line"]}"/>

</g>
''')

    return svg_document(
        1200,
        330,
        "Engineering practice",
        "Six areas of software engineering practice and their supporting technologies.",
        "".join(parts)
    )


# ============================================================
# PROJECTS
# ============================================================

PROJECTS = [

    (
        "game-platform",
        "Game Arena",
        "Multiplayer game discovery, player matching and live sessions.",
        "REACT / TYPESCRIPT",
        "PRODUCT"
    ),

    (
        "server-games",
        "Server Games",
        "Authoritative Colyseus server for multiplayer game rooms.",
        "COLYSEUS / TYPESCRIPT",
        "REAL-TIME"
    ),

    (
        "liveKit-dashboard",
        "LiveKit Dashboard",
        "Operations interface for a self-hosted LiveKit deployment.",
        "LIVEKIT / WEBRTC",
        "INFRASTRUCTURE"
    ),

    (
        "fluxo-api",
        "Fluxo API",
        "Modular ERP backend for assets, finance, employees and payroll.",
        "NODE.JS / TYPESCRIPT",
        "BACKEND"
    ),

    (
        "compagnon",
        "Compagnon",
        "An agentic development tool built around tools and reusable skills.",
        "TYPESCRIPT / PYTHON",
        "DEVELOPER TOOLING"
    ),

    (
        "umuragizi",
        "Umuragizi",
        "Livestock records, feeding, health, reminders and farm costs.",
        "FLUTTER / DART",
        "MOBILE"
    ),

    (
        "Gevent-Backend",
        "GEvent Backend",
        "REST API for an event-management product in Burundi.",
        "DJANGO / DRF",
        "BACKEND"
    ),

    (
        "full-axios-client",
        "Full Axios Client",
        "Reusable Axios client with configurable authentication strategies.",
        "TYPESCRIPT / AXIOS",
        "LIBRARY"
    ),

    (
        "trigonometrie",
        "Trigonometrie",
        "An interactive Fourier epicycles experiment using Canvas.",
        "JAVASCRIPT / CANVAS",
        "EXPERIMENT"
    ),

]


def project_card(t, repo, name, description, stack, category):

    body = f'''
<rect width="580" height="168" fill="{t["bg"]}"/>

<path d="M0 1H580M0 167H580"
      stroke="{t["line"]}"/>

<text x="20" y="31"
      fill="{t["accent2"]}"
      font-family="{MONO}"
      font-size="11"
      letter-spacing="1.5">
{escape(category)}
</text>

<text x="20" y="69"
      fill="{t["ink"]}"
      font-family="{SANS}"
      font-size="25"
      font-weight="700">
{escape(name)}
</text>

<text x="20" y="99"
      fill="{t["muted"]}"
      font-family="{SANS}"
      font-size="14">
{escape(description)}
</text>

<text x="20" y="139"
      fill="{t["accent"]}"
      font-family="{MONO}"
      font-size="12"
      letter-spacing=".5">
{escape(stack)}
</text>

<text x="558" y="31"
      text-anchor="end"
      fill="{t["quiet"]}"
      font-family="{MONO}"
      font-size="11">
/{escape(repo)}
</text>
'''

    return svg_document(
        580,
        168,
        f"{name} — project",
        description,
        body
    )


# ============================================================
# TECHNICAL INTERESTS
# ============================================================

INTERESTS = [

    "Distributed systems",
    "Real-time communication",
    "WebRTC",
    "AI agents",
    "Software architecture",
    "Performance engineering",
    "Open-source software",

]


def interests(t):

    rows = [

        f'<rect width="560" height="330" fill="{t["bg"]}"/>'

    ]

    for i, item in enumerate(INTERESTS):

        y = 55 + i * 37

        rows.append(f'''
<text x="0" y="{y}"
      fill="{t["accent2"]}"
      font-family="{MONO}"
      font-size="12">
0{i + 1}
</text>
''')

        rows.append(f'''
<text x="42" y="{y}"
      fill="{t["ink"]}"
      font-family="{SANS}"
      font-size="19">
{escape(item)}
</text>
''')

        rows.append(f'''
<path d="M0 {y + 13}H540"
      stroke="{t["line"]}"/>
''')

    return svg_document(
        560,
        330,
        "Current engineering interests",
        "A concise list of current technical interests.",
        "".join(rows)
    )


# ============================================================
# FOOTER
# ============================================================

def footer(t):

    body = f'''
<rect width="1200" height="112" fill="{t["bg"]}"/>

<path d="M0 12H1200"
      stroke="{t["line"]}"/>

<text x="0" y="54"
      fill="{t["ink"]}"
      font-family="{SANS}"
      font-size="22"
      font-weight="700">
Build carefully. Ship responsibly.
</text>

<text x="0" y="82"
      fill="{t["muted"]}"
      font-family="{MONO}"
      font-size="12">
JANEIRO HURLEY / BURUNDI, EAST AFRICA
</text>

<text x="1200" y="82"
      text-anchor="end"
      fill="{t["quiet"]}"
      font-family="{MONO}"
      font-size="11">
SOFTWARE ENGINEERING
</text>
'''

    return svg_document(
        1200,
        112,
        "Janeiro Hurley — footer",
        "A minimal footer for Janeiro Hurley's engineering portfolio.",
        body
    )


# ============================================================
# GENERATION
# ============================================================

def main():

    generated = []

    for mode, theme in THEMES.items():

        # Hero banner
        generated.append(
            save(
                f"hero-{mode}.svg",
                hero(theme)
            )
        )

        # Engineering specializations
        generated.append(
            save(
                f"specializations-{mode}.svg",
                specializations(theme)
            )
        )

        # Technical interests
        generated.append(
            save(
                f"interests-{mode}.svg",
                interests(theme)
            )
        )

        # Footer
        generated.append(
            save(
                f"footer-{mode}.svg",
                footer(theme)
            )
        )

        # Individual project cards
        for repo, name, desc, stack, category in PROJECTS:

            filename = (
                f"project-{repo.lower()}-{mode}.svg"
            )

            generated.append(
                save(
                    filename,
                    project_card(
                        theme,
                        repo,
                        name,
                        desc,
                        stack,
                        category
                    )
                )
            )

        # ComLab
        generated.append(
            save(
                f"project-comlab-{mode}.svg",

                project_card(
                    theme,
                    "comlab",
                    "ComLab",
                    "Communities, events, opportunities, messaging and video meetings.",
                    "DJANGO / REACT / FLUTTER",
                    "RUNDINOVA PRODUCT"
                )
            )
        )

    print()
    print("=" * 55)
    print("JANEIRO HURLEY — GITHUB PROFILE VISUALS")
    print("=" * 55)
    print(f"Generated files : {len(generated)}")
    print(f"Output directory: {OUT}")
    print("=" * 55)


if __name__ == "__main__":
    main()

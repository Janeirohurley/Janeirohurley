"""Génère les visuels SVG du profil GitHub (thèmes clair et sombre)."""
import os
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
os.makedirs(OUT, exist_ok=True)

THEMES = {
    "dark": dict(bg="#0b1220", bg2="#111a2e", card="#0f182b", line="#1e2a44", ink="#e6edf7",
                 soft="#93a4bf", accent="#3b82f6", accent2="#22d3ee", chip="#14213a"),
    "light": dict(bg="#f5f8fc", bg2="#e9f0fa", card="#ffffff", line="#d7e1ef", ink="#0b1220",
                  soft="#475569", accent="#1d4ed8", accent2="#0891b2", chip="#eef3fb"),
}
FONT = "'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Consolas, monospace"


def save(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)


def hero(t, mode):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="320" viewBox="0 0 1200 320" role="img" aria-labelledby="t d">
<title id="t">Janeiro Hurley — Software Engineer</title>
<desc id="d">Full-Stack Engineering, Distributed Systems, Mobile and Infrastructure. Burundi, East Africa.</desc>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
  <linearGradient id="ac" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/></linearGradient>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{t['line']}" stroke-width="1" opacity=".55"/></pattern>
  <radialGradient id="glow" cx=".82" cy=".35" r=".45"><stop offset="0" stop-color="{t['accent']}" stop-opacity=".35"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></radialGradient>
  <style>
    .pulse {{ animation: pulse 4s ease-in-out infinite; transform-origin: 980px 140px; }}
    .orbit {{ animation: spin 24s linear infinite; transform-origin: 980px 150px; }}
    .blink {{ animation: blink 1.2s steps(2) infinite; }}
    @keyframes pulse {{ 0%,100% {{ opacity: .55 }} 50% {{ opacity: 1 }} }}
    @keyframes spin {{ to {{ transform: rotate(360deg) }} }}
    @keyframes blink {{ 50% {{ opacity: 0 }} }}
    @media (prefers-reduced-motion: reduce) {{ .pulse, .orbit, .blink {{ animation: none }} }}
  </style>
</defs>
<rect width="1200" height="320" rx="20" fill="url(#bg)"/>
<rect width="1200" height="320" rx="20" fill="url(#grid)"/>
<rect width="1200" height="320" rx="20" fill="url(#glow)" class="pulse"/>
<g class="orbit" fill="none" stroke="{t['accent']}" stroke-opacity=".5">
  <circle cx="980" cy="150" r="92" stroke-dasharray="4 10"/>
  <circle cx="980" cy="150" r="58"/>
  <circle cx="1072" cy="150" r="7" fill="{t['accent2']}" stroke="none"/>
  <circle cx="922" cy="150" r="5" fill="{t['accent']}" stroke="none"/>
</g>
<g transform="translate(980 150)" fill="none" stroke="{t['ink']}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
  <path d="M-26 -16 L-42 0 L-26 16"/><path d="M26 -16 L42 0 L26 16"/><path d="M8 -24 L-8 24" stroke="{t['accent2']}"/>
</g>
<text x="72" y="92" fill="{t['accent']}" font-family="{MONO}" font-size="16" letter-spacing="3">&gt; hello, world<tspan class="blink" fill="{t['accent2']}">_</tspan></text>
<text x="70" y="160" fill="{t['ink']}" font-family="{FONT}" font-size="64" font-weight="800" letter-spacing="2">JANEIRO HURLEY</text>
<rect x="72" y="178" width="140" height="4" rx="2" fill="url(#ac)"/>
<text x="72" y="216" fill="{t['ink']}" font-family="{FONT}" font-size="22" font-weight="700" letter-spacing="6">SOFTWARE ENGINEER</text>
<text x="72" y="252" fill="{t['soft']}" font-family="{FONT}" font-size="18">Full-Stack Engineering  ·  Distributed Systems  ·  Mobile  ·  Infrastructure</text>
<text x="72" y="284" fill="{t['soft']}" font-family="{MONO}" font-size="14">◉ Burundi, East Africa</text>
</svg>"""


ICONS = {
    "server": '<rect x="-14" y="-14" width="28" height="11" rx="3"/><rect x="-14" y="3" width="28" height="11" rx="3"/><circle cx="-8" cy="-8.5" r="1.6" fill="CUR"/><circle cx="-8" cy="8.5" r="1.6" fill="CUR"/>',
    "layout": '<rect x="-15" y="-13" width="30" height="26" rx="4"/><path d="M-15 -4H15M-4 -4V13"/>',
    "phone": '<rect x="-9" y="-16" width="18" height="32" rx="4"/><path d="M-3 11H3"/>',
    "bolt": '<path d="M3 -16 L-9 3 H1 L-3 16 L9 -3 H-1 Z"/>',
    "cloud": '<path d="M-12 9 H11 A7 7 0 0 0 9 -5 A10 10 0 0 0 -10 -2 A6 6 0 0 0 -12 9 Z"/>',
    "spark": '<path d="M0 -15 L3 -3 L15 0 L3 3 L0 15 L-3 3 L-15 0 L-3 -3 Z"/>',
}

SPECS = [
    ("server", "Backend Engineering", "Django · DRF · Node.js APIs", "Auth, permissions, data models"),
    ("layout", "Frontend Engineering", "React · TypeScript · Vite", "Fast, accessible product UIs"),
    ("phone", "Mobile Engineering", "Flutter · Kotlin · Expo", "One API, native-feeling apps"),
    ("bolt", "Real-Time Systems", "Centrifugo · LiveKit · Colyseus", "Presence, calls, multiplayer"),
    ("cloud", "Infrastructure & DevOps", "Docker · Nginx · CI/CD", "Linux servers, production deploys"),
    ("spark", "AI & Developer Tooling", "Agents · npm libraries", "Automation and reusable tools"),
]


def specs(t, mode):
    w, h, cols = 1200, 300, 3
    cw, ch, gap = 392, 132, 12
    cards = []
    for i, (icon, title, stack, line) in enumerate(SPECS):
        x = (i % cols) * (cw + gap)
        y = (i // cols) * (ch + gap)
        ic = ICONS[icon].replace("CUR", t["accent"])
        cards.append(f"""<g transform="translate({x} {y})">
  <rect width="{cw}" height="{ch}" rx="14" fill="{t['card']}" stroke="{t['line']}"/>
  <rect x="22" y="24" width="48" height="48" rx="12" fill="{t['chip']}"/>
  <g transform="translate(46 48)" fill="none" stroke="{t['accent']}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round">{ic}</g>
  <text x="88" y="46" fill="{t['ink']}" font-family="{FONT}" font-size="19" font-weight="700">{escape(title)}</text>
  <text x="88" y="70" fill="{t['accent']}" font-family="{MONO}" font-size="13">{escape(stack)}</text>
  <text x="22" y="108" fill="{t['soft']}" font-family="{FONT}" font-size="15">{escape(line)}</text>
</g>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h - 12}" viewBox="0 0 {w} {h - 12}" role="img" aria-labelledby="t">
<title id="t">Engineering specializations: {escape(', '.join(s[1] for s in SPECS))}</title>
{''.join(cards)}
</svg>"""


PROJECTS = [
    ("game-platform", "Game Arena", "Real-time multiplayer gaming platform: discover games, find players, join live matches.", ["React", "TypeScript", "Docker"], "Platform"),
    ("server-games", "Server Games", "Authoritative Colyseus server powering Game Arena's multiplayer rooms.", ["Colyseus", "Node.js", "TypeScript"], "Real-time"),
    ("liveKit-dashboard", "LiveKit Dashboard", "Operator console for self-hosted LiveKit: rooms, participants, tokens, egress.", ["LiveKit", "WebRTC", "TypeScript"], "Infrastructure"),
    ("fluxo-api", "Fluxo API", "Modular, multi-tenant ERP backend: assets, finance, employees and payroll.", ["Node.js", "TypeScript", "SaaS"], "Backend"),
    ("compagnon", "Compagnon", "Autonomous AI development agent that observes and improves its environment.", ["TypeScript", "Python", "AI agents"], "AI tooling"),
    ("umuragizi", "Umuragizi", "Livestock management app: animals, feeding, health records, reminders, costs.", ["Flutter", "Dart", "Mobile"], "Mobile"),
    ("Gevent-Backend", "GEvent Backend", "REST API for GEvent, an event management platform for Burundi.", ["Django", "DRF", "Python"], "Backend"),
    ("full-axios-client", "Full Axios Client", "Configurable Axios client with multiple auth strategies. Published on npm.", ["TypeScript", "Axios", "npm"], "Library"),
    ("trigonometrie", "Trigonometrie", "Interactive Fourier epicycles studio: closed curves rebuilt from rotating circles.", ["JavaScript", "Canvas", "Math"], "Interactive"),
]


def wrap(text, width=58):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    lines.append(cur)
    return lines[:3]


def project_card(t, name, desc, tags, kind, w=580, h=200):
    lines = "".join(
        f'<text x="28" y="{104 + i * 22}" fill="{t["soft"]}" font-family="{FONT}" font-size="15">{escape(l)}</text>'
        for i, l in enumerate(wrap(desc))
    )
    chips, x = [], 28
    for tag in tags:
        cw = 16 + 8 * len(tag)
        chips.append(f'<rect x="{x}" y="160" width="{cw}" height="24" rx="12" fill="{t["chip"]}" stroke="{t["line"]}"/>'
                     f'<text x="{x + cw / 2}" y="176" text-anchor="middle" fill="{t["accent"]}" font-family="{MONO}" font-size="12">{escape(tag)}</text>')
        x += cw + 8
    initials = "".join(p[0] for p in name.split()[:2]).upper() if len(name.split()) > 1 else name[:2].title()
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
<title id="t">{escape(name)} — {escape(desc)}</title>
<defs><linearGradient id="a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/></linearGradient></defs>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="16" fill="{t['card']}" stroke="{t['line']}"/>
<rect x=".5" y=".5" width="6" height="{h - 1}" rx="3" fill="url(#a)"/>
<rect x="28" y="26" width="44" height="44" rx="11" fill="url(#a)"/>
<text x="50" y="55" text-anchor="middle" fill="#ffffff" font-family="{FONT}" font-size="17" font-weight="800">{initials}</text>
<text x="86" y="46" fill="{t['ink']}" font-family="{FONT}" font-size="21" font-weight="700">{escape(name)}</text>
<text x="86" y="67" fill="{t['accent']}" font-family="{MONO}" font-size="12" letter-spacing="2">{escape(kind.upper())}</text>
{lines}
{''.join(chips)}
</svg>"""


INTERESTS = ["Distributed systems", "Real-time communication", "WebRTC", "AI agents",
             "Software architecture", "Performance engineering", "Open source"]


def interests(t, mode):
    chips, x, y, w = [], 0, 0, 1200
    for item in INTERESTS:
        cw = 56 + int(10.2 * len(item)) + (12 if any(c.isupper() for c in item[1:]) else 0)
        if x + cw > w:
            x, y = 0, y + 56
        chips.append(f'<g transform="translate({x} {y})"><rect width="{cw}" height="44" rx="22" fill="{t["card"]}" stroke="{t["line"]}"/>'
                     f'<circle cx="24" cy="22" r="5" fill="{t["accent2"]}"/>'
                     f'<text x="38" y="28" fill="{t["ink"]}" font-family="{FONT}" font-size="16" font-weight="600">{escape(item)}</text></g>')
        x += cw + 12
    hh = y + 46
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{hh}" viewBox="0 0 {w} {hh}" role="img" aria-labelledby="t">
<title id="t">Engineering interests: {', '.join(INTERESTS)}</title>
{''.join(chips)}
</svg>"""


def footer(t, mode):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="120" viewBox="0 0 1200 120" role="img" aria-labelledby="t">
<title id="t">Building software. Solving problems. Engineering possibilities.</title>
<defs><linearGradient id="a" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['accent']}" stop-opacity="0"/><stop offset=".5" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}" stop-opacity="0"/></linearGradient></defs>
<rect x="300" y="18" width="600" height="2" fill="url(#a)"/>
<text x="600" y="66" text-anchor="middle" fill="{t['ink']}" font-family="{FONT}" font-size="22" font-weight="600">Building software. Solving problems. Engineering possibilities.</text>
<text x="600" y="98" text-anchor="middle" fill="{t['soft']}" font-family="{MONO}" font-size="14">— from Burundi, East Africa —</text>
</svg>"""


for mode, t in THEMES.items():
    save(f"hero-{mode}.svg", hero(t, mode))
    save(f"specializations-{mode}.svg", specs(t, mode))
    save(f"interests-{mode}.svg", interests(t, mode))
    save(f"footer-{mode}.svg", footer(t, mode))
    for repo, name, desc, tags, kind in PROJECTS:
        save(f"project-{repo.lower()}-{mode}.svg", project_card(t, name, desc, tags, kind))
    save(f"project-comlab-{mode}.svg", project_card(
        t, "ComLab", "Innovation and collaboration platform: communities, events, opportunities, messaging, video meetings.",
        ["Django", "React", "Flutter"], "RundiNova initiative"))
print(len(os.listdir(OUT)), "assets")

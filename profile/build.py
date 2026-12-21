"""Draws the README header and repo cards in the style of alexratrio.github.io.

Run `python profile/build.py` after changing the text below. No dependencies.
"""
import base64
import textwrap
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
VIOLET, LINK, CYAN, GREEN = "#8b6bff", "#b8a4ff", "#36e2ec", "#4fd154"
TEXT, DIM, FAINT = "#f2f2f2", "#c2c2c2", "#a3a3a3"
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, 'DejaVu Sans Mono', monospace"
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
CREDIT = "Rome, 14 Feb 2024. Contains modified Copernicus Sentinel data 2024"

# file, name on the card, text, tags
CARDS = [
    ("hermes", "hermes-local-stack", "A local research agent for any AI assistant: an open-weights model in an isolated Docker sandbox that any MCP client can delegate web research and code jobs to.", ["agents", "MCP", "local LLMs", "Docker"]),
    ("eve-mcp", "eve-esa/mcp-tool-registry", "MCP tools for EVE, the open-source multi-agent platform for Earth Observation, built by the EVE team and the community.", ["agents", "MCP", "Earth Observation"]),
    ("crpo", "heig-iict-ida/crpo", "Computer-assisted poem creation: language models that write poems with a human in the loop.", ["research", "generation", "creativity"]),
    ("phd", "phd", "Code, configs and LaTeX for my EPFL PhD on regularization techniques for low-resource machine translation.", ["research", "NMT", "regularization"]),
    ("trackdigger", "trackdigger", "Turns YouTube playlists and long mixes into a tidy offline MP3 library, tagged, filed with covers and synced to your phone.", ["tool", "Python", "music", "MCP"]),
    ("graywell", "graywell", "Top-down, real-time horde defence in pixel art. Hold a beacon through the night against an alien swarm that reads your defences.", ["game", "Godot"]),
]


def text(x, y, size, fill, body, font=MONO, extra=""):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" {extra}>{body}</text>'


def prompt(x, y, size, command):
    return text(x, y, size, FAINT, f'<tspan fill="{GREEN}">➜</tspan><tspan fill="{CYAN}" font-weight="700" dx="8">~</tspan><tspan dx="8">{command}</tspan>')


def header(w, h, name_size, body_size, stacked):
    photo = base64.b64encode((HERE / "background.jpg").read_bytes()).decode()
    m = 18                      # satellite image showing around the window
    x, right = m + 26, w - m
    steps = ["research", "training", "evaluation", "agents", "product"]
    arrow = f'<tspan fill="#6f6f74" dx="7">▸</tspan><tspan dx="7">'
    join = lambda s: s[0] + "".join(arrow + t + "</tspan>" for t in s[1:])
    y = m + 34 + 36
    out = [prompt(x, y, body_size - 1, "whoami")]
    y += name_size + 14
    out.append(text(x, y, name_size, "#fff", "Àlex R. Atrio", extra='font-weight="700"'))
    y += body_size + 20
    out.append(text(x, y, body_size, FAINT, "AI, end to end:"))
    for line in ([steps[:3], steps[3:]] if stacked else [steps]):
        y += body_size + 10
        out.append(text(x, y, body_size, FAINT, ("▸ " if line[0] == "agents" else "") + join(line)))
    y += body_size + 24
    out.append(prompt(x, y, body_size - 1, f'open <tspan fill="{LINK}" text-decoration="underline">alexratrio.github.io</tspan><tspan fill="{LINK}" dx="5">↗</tspan><tspan fill="{TEXT}" dx="6">▍<animate attributeName="opacity" values="1;1;0;0" dur="1.2s" repeatCount="indefinite"/></tspan>'))
    lights = "".join(f'<circle cx="{m + 20 + 20 * i}" cy="{m + 17}" r="6" fill="{c}"/>' for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Àlex R. Atrio. AI, end to end: research, training, evaluation, agents, product">
<defs><clipPath id="o"><rect width="{w}" height="{h}" rx="12"/></clipPath><clipPath id="w"><rect x="{m}" y="{m}" width="{w - 2 * m}" height="{h - 2 * m - 12}" rx="10"/></clipPath></defs>
<g clip-path="url(#o)"><image href="data:image/jpeg;base64,{photo}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice"/>
<g clip-path="url(#w)"><rect x="{m}" y="{m}" width="{w - 2 * m}" height="{h}" fill="#161618" fill-opacity="0.9"/><rect x="{m}" y="{m}" width="{w - 2 * m}" height="34" fill="#2c2c2e"/></g>
<rect x="{m + .5}" y="{m + .5}" width="{w - 2 * m - 1}" height="{h - 2 * m - 13}" rx="10" fill="none" stroke="#fff" stroke-opacity="0.18"/>
{lights}{text(w / 2, m + 21.5, 12.5, "#b9b9bb", "alexratrio — -zsh", SANS, 'font-weight="600" text-anchor="middle"')}
{"".join(out)}
<rect y="{h - 26}" x="{m - 4}" width="{len(CREDIT) * 4.9 + 8:.0f}" height="16" rx="3" fill="#000" fill-opacity="0.45"/>{text(m, h - 14.5, 9, "#fff", CREDIT, SANS, 'fill-opacity="0.8"')}
</g></svg>'''


def card(name, body, tags):
    w, h, x = 400, 196, 20
    lines = textwrap.wrap(body, 45)
    assert len(lines) <= 4, name
    out = [f'<path transform="translate({x} 17)" d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z" fill="#3d8bd9" fill-opacity="0.35" stroke="#6fb1ff" stroke-width="1.6" stroke-linejoin="round"/>',
           text(x + 34, 35, 17, "#fff", f'{escape(name)}/<tspan fill="{LINK}" font-size="13" text-decoration="none" dx="5">↗</tspan>', extra='font-weight="700"'),
           ]
    out += [text(x, 66 + 21 * i, 13.2, DIM, escape(l)) for i, l in enumerate(lines)]
    for t in tags:
        tw = len(t) * 7.3 + 14
        out.append(f'<rect x="{x + .5}" y="{h - 39.5}" width="{tw:.0f}" height="21" rx="4" fill="none" stroke="#fff" stroke-opacity="0.18"/>')
        out.append(text(round(x + tw / 2, 1), h - 24.5, 12, FAINT, escape(t), extra='text-anchor="middle"'))
        x += round(tw) + 7
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(name)}: {escape(body)}"><rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="10" fill="#1c1c1e" stroke="#3a3a3d"/>{"".join(out)}</svg>'


(HERE / "header.svg").write_text(header(860, 306, 46, 16, False))
(HERE / "header-phone.svg").write_text(header(400, 306, 31, 14, True))
for file, *rest in CARDS:
    (HERE / f"card-{file}.svg").write_text(card(*rest))

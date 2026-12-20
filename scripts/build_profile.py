#!/usr/bin/env python3
"""Generate the profile README visuals: project cards and the lineage diagram.

Run from the repo root:  python3 scripts/build_profile.py
Edit PROJECTS / LINEAGE below, rerun, and commit the regenerated SVGs.
"""
import base64
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "assets" / "icons"
CARDS = ROOT / "assets" / "cards"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"

THEMES = {
    "light": dict(bg="#ffffff", border="#d1d9e0", fg="#1f2328", muted="#59636e", grid="#d1d9e0",
                  pill="#f6f8fa",
                  accent={"eff": "#0969da", "agt": "#8250df"},
                  tint={"eff": "#ddf4ff", "agt": "#fbefff"}),
    "dark": dict(bg="#0d1117", border="#3d444d", fg="#f0f6fc", muted="#9198a1", grid="#3d444d",
                 pill="#151b23",
                 accent={"eff": "#4493f8", "agt": "#ab7df8"},
                 tint={"eff": "#121d2f", "agt": "#271052"}),
}

# key, name, group, venue, highlight, detail lines, stars (shown when set), icon file or monogram.
# highlight is a big number (str) or a short key-aspect phrase (list of lines).
PROJECTS = [
    ("jetspec-plus-plus", "JetSpec++", "eff", "ICLR'27", "1,361", ["tokens/s for a single", "request on GB200"], "278", "jetspec-plus-plus.png"),
    ("jetspec", "JetSpec", "eff", "ICLR'27", "10.76", ["tokens accepted per", "step on MATH-500"], "278", "jetspec.png"),
    ("jacobi-forcing", "Jacobi Forcing", "eff", "ICML'26", "4.5×", ["wall-clock speedup", "on coding and math"], "119", "jacobi-forcing.png"),
    ("cllms", "CLLMs", "eff", "ICML'24", "3.4×", ["LLM consistency distillation"], "417", "cllms.png"),
    ("osd", "OSD", "eff", "ICML'24", "2.17×", ["online learning for SD"], None, "OSD"),
    ("wmeval", "WMEval", "agt", "arXiv'26", ["Grounded in", "simulation"], ["interactive world models", "scored against Unity"], None, "lmgame-bench.png"),
    ("videoscience-bench", "VideoScience-Bench", "agt", "ECCV'26", ["Video models", "as reasoners"], ["scientific understanding", "in physics and chemistry"], None, "videoscience-bench.png"),
    ("stronger-mas", "Stronger-MAS", "agt", "ICLR'26", ["Multi-agent RL"], ["on-policy training for", "collaborative LLMs"], "230", "stronger-mas.png"),
    ("lmgame-bench", "LMGame-Bench", "agt", "ICLR'26", ["Games as evals"], ["LLM agents tested on", "classic video games"], "1.0k", "lmgame-bench.png"),
    ("game-arena", "GameArena", "agt", "ICLR'25", ["Live games", "with humans"], ["fine-grained reasoning", "measured in the wild"], None, "lmgame-bench.png"),
]

STAR = "M8 .25a.75.75 0 0 1 .673.418l1.882 3.815 4.21.612a.75.75 0 0 1 .416 1.279l-3.046 2.97.719 4.192a.75.75 0 0 1-1.088.791L8 12.347l-3.766 1.98a.75.75 0 0 1-1.088-.79l.72-4.194L.818 6.374a.75.75 0 0 1 .416-1.28l4.21-.611L7.327.668A.75.75 0 0 1 8 .25Z"


def card(theme, key, name, group, venue, number, label, stars, icon):
    t = THEMES[theme]
    acc, tint = t["accent"][group], t["tint"][group]
    W, H = 168, 152
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
         f'width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(name)}: {escape(number if isinstance(number, str) else " ".join(number))} {escape(" ".join(label))}">',
         f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>']
    if icon.endswith(".png"):
        b64 = base64.b64encode((ICONS / icon).read_bytes()).decode()
        o.append(f'<image x="12" y="11" width="30" height="30" xlink:href="data:image/png;base64,{b64}"/>')
    else:
        o.append(f'<rect x="12" y="11" width="30" height="30" rx="7" fill="{tint}"/>')
        o.append(f'<text x="27" y="30" text-anchor="middle" font-family="{FONT}" font-size="{11 if len(icon) < 3 else 9.5}" font-weight="700" fill="{acc}">{icon}</text>')
    vw = len(venue) * 5.4 + 12
    o.append(f'<rect x="{W-12-vw:.1f}" y="16" width="{vw:.1f}" height="18" rx="9" fill="{tint}"/>')
    o.append(f'<text x="{W-12-vw/2:.1f}" y="28.5" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="600" fill="{acc}">{escape(venue)}</text>')
    o.append(f'<text x="12" y="61" font-family="{FONT}" font-size="12.5" font-weight="700" fill="{t["fg"]}">{escape(name)}</text>')
    if isinstance(number, str):     # big number
        o.append(f'<text x="12" y="93" font-family="{FONT}" font-size="26" font-weight="700" fill="{acc}">{escape(number)}</text>')
        y0 = 111
    else:                           # key-aspect phrase, one or two lines
        for i, line in enumerate(number):
            o.append(f'<text x="12" y="{83 + 17*i}" font-family="{FONT}" font-size="14.5" font-weight="700" fill="{acc}">{escape(line)}</text>')
        y0 = 83 + 17 * (len(number) - 1) + 17
    for i, line in enumerate(label):
        o.append(f'<text x="12" y="{y0 + 13*i}" font-family="{FONT}" font-size="{10 if len(line) <= 25 else 9.3}" fill="{t["muted"]}">{escape(line)}</text>')
    if stars:
        o.append(f'<g transform="translate({W-12-len(stars)*5.6-13:.1f},130) scale(0.62)" fill="{t["muted"]}"><path d="{STAR}"/></g>')
        o.append(f'<text x="{W-12}" y="139" text-anchor="end" font-family="{FONT}" font-size="9.5" fill="{t["muted"]}">{stars}</text>')
    o.append("</svg>")
    return "\n".join(o)


# ---- lineage diagram -------------------------------------------------------
# rows: (row label, group); nodes: (name, row index, first arXiv release as a decimal year)
ROWS = [("speculative decoding", "eff"), ("parallel decoding", "eff"),
        ("multi-agent RL", "agt"), ("interactive omni-agent & eval", "agt"), ("interactive agent & eval", "agt")]
NODES = [
    ("OSD", 0, 2023.79), ("JetSpec", 0, 2026.12), ("JetSpec++", 0, 2026.62),
    ("CLLMs", 1, 2024.17), ("Jacobi Forcing", 1, 2025.5),
    ("GameArena", 4, 2024.58), ("LMGame-Bench", 4, 2025.14),
    ("Stronger-MAS", 2, 2025.79),
    ("VideoScience-Bench", 3, 2025.92), ("WMEval", 3, 2026.79),
]
EDGES = [("OSD", "JetSpec"), ("JetSpec", "JetSpec++"), ("CLLMs", "Jacobi Forcing"), ("Jacobi Forcing", "JetSpec"),
         ("GameArena", "LMGame-Bench"), ("LMGame-Bench", "Stronger-MAS"), ("VideoScience-Bench", "WMEval"),
         ("LMGame-Bench", "WMEval")]


def lineage(theme):
    t = THEMES[theme]
    W, LEFT, T0, PXY = 950, 202, 2023.6, 197.0
    ROWH, TOP, PH = 40, 30, 22
    H = TOP + ROWH * len(ROWS) + 34
    x_of = lambda yr: LEFT + (yr - T0) * PXY
    y_of = lambda r: TOP + ROWH * r + (10 if r >= 2 else 0)  # small gap between the two groups
    pos, last_end = {}, {}
    for name, r, yr in sorted(NODES, key=lambda n: n[2]):
        w = len(name) * 7.1 + 22
        x = max(x_of(yr), last_end.get(r, 0) + 16)
        pos[name] = (x, y_of(r), w, ROWS[r][1])
        last_end[r] = x + w
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
         f'aria-label="Research lineage: how the projects build on each other, by first release date">',
         "<defs>"]
    for g in ("eff", "agt"):
        o.append(f'<marker id="a-{g}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
                 f'<path d="M0 0L8 4L0 8z" fill="{t["accent"][g]}"/></marker>')
    o.append("</defs>")
    o.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>')
    base = TOP + ROWH * len(ROWS) + 12
    for yr in (2024, 2025, 2026, 2027):
        x = x_of(yr)
        o.append(f'<line x1="{x:.1f}" y1="14" x2="{x:.1f}" y2="{base}" stroke="{t["grid"]}" stroke-dasharray="2 4"/>')
        o.append(f'<text x="{x:.1f}" y="{base+14}" text-anchor="middle" font-family="{FONT}" font-size="10.5" fill="{t["muted"]}">{yr}</text>')
    o.append(f'<text x="{LEFT-18}" y="{base+14}" text-anchor="end" font-family="{FONT}" font-size="10.5" fill="{t["muted"]}">first released</text>')
    for i, (label, g) in enumerate(ROWS):
        y = y_of(i)
        o.append(f'<text x="{LEFT-18}" y="{y+PH/2+3.5:.1f}" text-anchor="end" font-family="{FONT}" font-size="10.5" fill="{t["muted"]}">{escape(label)}</text>')
    for g, r0, r1, title in (("eff", 0, 1, "EFFICIENT GENERATION"), ("agt", 2, 4, "AGENTS & EVALUATION")):
        ya, yb = y_of(r0) + 1, y_of(r1) + PH - 1
        o.append(f'<line x1="14" y1="{ya}" x2="14" y2="{yb}" stroke="{t["accent"][g]}" stroke-width="3" stroke-linecap="round"/>')
    for a, b in EDGES:
        ax, ay, aw, g = pos[a]
        bx, by, bw, _ = pos[b]
        acc = t["accent"][g]
        if ay == by:
            d = f"M{ax+aw+2:.1f} {ay+PH/2} L{bx-3:.1f} {by+PH/2}"
        else:
            lo, hi = max(ax, bx) + 12, min(ax + aw, bx + bw) - 12
            if lo <= hi:    # pills overlap in x: vertical arrow, kept clear of pills in rows it passes
                between = [(px, px + pw) for px, py, pw, _ in pos.values() if min(ay, by) < py < max(ay, by)]
                clear = lambda c: min([abs(c - e) if not (l <= c <= r) else -1 for l, r in between for e in (l, r)] or [1e9])
                x = max(((lo + hi) / 2, lo, hi), key=clear)
                d = (f"M{x:.1f} {ay-2} L{x:.1f} {by+PH+3}" if by < ay
                     else f"M{x:.1f} {ay+PH+2} L{x:.1f} {by-3}")
            else:           # no overlap: run along the source row, then turn into the target
                tx, y1, r = bx + bw / 2, ay + PH / 2, 8
                blocked = any(px - 4 <= tx <= px + pw + 4 for px, py, pw, _ in pos.values()
                              if min(ay, by) < py < max(ay, by))
                if blocked and bx > ax + aw:   # a pill sits under the turn: drop from the source, then enter the target's side
                    sx, y2 = ax + aw - 16, by + PH / 2
                    start, turn = (ay + PH + 2, y2 - r) if by > ay else (ay - 2, y2 + r)
                    d = f"M{sx:.1f} {start} L{sx:.1f} {turn} Q{sx:.1f} {y2} {sx+r:.1f} {y2} L{bx-3:.1f} {y2}"
                else:
                    turn, end = (y1 + r, by - 3) if by > ay else (y1 - r, by + PH + 3)
                    d = f"M{ax+aw+2:.1f} {y1} L{tx-r:.1f} {y1} Q{tx:.1f} {y1} {tx:.1f} {turn} L{tx:.1f} {end}"
        o.append(f'<path d="{d}" fill="none" stroke="{acc}" stroke-width="1.4" marker-end="url(#a-{g})"/>')
    for name, (x, y, w, g) in pos.items():
        o.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{PH}" rx="11" fill="{t["tint"][g]}" stroke="{t["accent"][g]}" stroke-width="1"/>')
        o.append(f'<text x="{x+w/2:.1f}" y="{y+PH/2+4:.1f}" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{t["fg"]}">{escape(name)}</text>')
    o.append("</svg>")
    return "\n".join(o)


def main():
    CARDS.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        for p in PROJECTS:
            (CARDS / f"{p[0]}-{theme}.svg").write_text(card(theme, *p))
        (ROOT / "assets" / f"lineage-{theme}.svg").write_text(lineage(theme))
    print(f"wrote {2*len(PROJECTS)} cards and 2 lineage diagrams")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Builds README.md and its animated SVG art from the data below.

Run from the repo root:  python scripts/build_assets.py
Every SVG comes in a dark and a light version; GitHub picks one with <picture>.
"""
import random
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
RAW = "https://raw.githubusercontent.com/tharun99856/tharun99856/main/assets/"
SNAKE = "https://raw.githubusercontent.com/tharun99856/tharun99856/output/"
SITE = "https://tharunrathod.me"
GH = "https://github.com/tharun99856/"

FONT = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": dict(bg="#0D1117", card="#161B22", line="#30363D", faint="#21262D",
                 mute="#8B949E", ink="#E6EDF3", live="#3FB950",
                 acc=["#E3C07E", "#EF9A7F", "#B2A6FF", "#7FD0E0"]),
    "light": dict(bg="#FFFFFF", card="#F6F8FA", line="#D0D7DE", faint="#D8DEE4",
                  mute="#59636E", ink="#1F2328", live="#1A7F37",
                  acc=["#9A6B14", "#B9472A", "#5B4BD6", "#0E7490"]),
}

TRACKS = [
    dict(slug="founders-office", name="Founder\u2019s Office",
         tagline="STRATEGY, PITCHES AND ZERO-TO-ONE EXECUTION",
         also=[("MAGGI CUSTOMS", f"{SITE}/product-studies/maggi-customs"),
               ("Edcore MCP server", f"{GH}edcore-mcp")],
         cards=[
             dict(id="edcore", title="Edcore", kicker="FOUNDER \u00b7 STARTUP",
                  body="Education platform for Indian students. Discovery, product, code, growth and the investor deck, solo.",
                  tags=["LIVE", "MCP SERVER"], href=f"{SITE}/flagship/edcore"),
             dict(id="bournvita", title="Bournvita reset", kicker="CASE COMPETITION \u00b7 3RD OF 97",
                  body="3rd place out of 97 colleges at MarkHub24: a co-built plan to win back parents after the sugar row.",
                  tags=["DECK", "3RD PLACE"], href=f"{SITE}/product-studies/bournvita-the-marketing-reset"),
             dict(id="kallu", title="KALLU \u00d7 IndoBevs", kicker="BRAND PITCH",
                  body="Pitched a packaged-toddy brand to IndoBevs, the company behind Bro Code. They passed, and I wrote down why.",
                  tags=["DECK"], href=f"{SITE}/product-studies/kallu-indobevs"),
             dict(id="helios", title="HELIOS", kicker="POLICY \u00b7 HACKATHON",
                  body="Costed three ways for India to pay for satellite checks on illegal buildings, and argued against the \u20b92,796 crore one.",
                  tags=["STRATEGY"], href=f"{SITE}/product-studies/helios-winter-hackathon"),
         ]),
    dict(slug="product", name="Product",
         tagline="TEARDOWNS, PROPOSALS AND PRODUCTS PEOPLE USE",
         also=[("ihateapplying", f"{SITE}/ai-ml/ihateapplying")],
         cards=[
             dict(id="tata-neu", title="Tata Neu teardown", kicker="PRODUCT TEARDOWN",
                  body="Why students buy once on Tata Neu and go dormant for months, and two product cases to fix it.",
                  tags=["TEARDOWN"], href=f"{SITE}/product-studies/tata-neu-product-teardown-gen-z-engagement-and"),
             dict(id="askfirst", title="AskFirst", kicker="AI AGENT \u00b7 E-COMMERCE",
                  body="A chat agent that rescues failed cash-on-delivery orders. Asks first, confirms the change, writes once.",
                  tags=["AGENT"], href=f"{SITE}/systems/askfirst"),
             dict(id="edit-journey", title="Edit Journey", kicker="UX FIX \u00b7 HYDERABAD METRO",
                  body="Spotted a refund trap in Hyderabad Metro\u2019s QR tickets, prototyped the fix in Figma and pitched it to them.",
                  tags=["FIGMA", "PITCH"], href=f"{SITE}/product-studies/edit-journey"),
             dict(id="food-delivery", title="Food delivery battle", kicker="BEHAVIOURAL TEARDOWN",
                  body="Five delivery apps taken apart, including an anchoring trick that inflated savings by \u20b970.",
                  tags=["TEARDOWN"], href=f"{SITE}/product-studies/food-delivery-battle"),
         ]),
    dict(slug="research", name="AI Research",
         tagline="HOW LANGUAGE MODELS BEHAVE, AND WHEN TO TRUST THEM",
         also=[("Phonological fidelity in Indo-European", f"{SITE}/research/phonological-fidelity-and-convergent")],
         cards=[
             dict(id="capitulation", title="The Capitulation Problem", kicker="PAPER \u00b7 SOLE AUTHOR",
                  body="When does a language model drop a correct answer under pushback? 484 trials.",
                  tags=["PAPER"], href=f"{SITE}/research/the-capitulation-problem"),
             dict(id="specialist", title="Specialist vs generalist", kicker="PAPER \u00b7 SOLE AUTHOR",
                  body="Specialist, generalist and hybrid LLMs compared on 75 algorithmic coding problems.",
                  tags=["PAPER", "CODE"], href=f"{SITE}/research/specialist-generalist-and-hybrid-llm"),
             dict(id="dramadapt", title="DramAdapt QA", kicker="AI EVAL \u00b7 DUBBING",
                  body="Checks Telugu dubbing scripts line by line before recording. Pre-registered test; it came back NO-GO.",
                  tags=["LIVE", "CODE"], href=f"{SITE}/ai-ml/dramadapt-qa"),
             dict(id="emotion", title="Dual-transformer emotion", kicker="PAPER \u00b7 CO-AUTHOR",
                  body="Two transformers with cross-attention for multimodal emotion recognition.",
                  tags=["PAPER"], href=f"{SITE}/research/dual-transformer-cross-attention-multimodal"),
         ]),
    dict(slug="engineering", name="Engineering",
         tagline="COMPILERS, DNA STORAGE AND FULL-STACK SYSTEMS",
         also=[("TravelChecker", f"{GH}TravelChecker"), ("SmartAsset", f"{GH}SmartAsset"),
               ("WAYFOUND", f"{GH}WAYFOUND")],
         cards=[
             dict(id="rune", title="rune", kicker="COMPILER \u00b7 PYTHON",
                  body="An optimising compiler that infers the algorithm from intent and proves it correct. 115 tests.",
                  tags=["DEMO", "\u2605 3"], href=f"{GH}rune"),
             dict(id="genome-commit", title="genome-commit", kicker="DNA STORAGE \u00b7 TYPESCRIPT",
                  body="Stores a Git repository in simulated DNA and recovers it byte for byte. Built for Kiroween 2026.",
                  tags=["CODE"], href=f"{GH}genome-commit"),
             dict(id="iitr-nexus", title="IITR Nexus", kicker="MCP \u00b7 CAMPUS AI",
                  body="One campus question routed in parallel across academics, library, dining, events and notices.",
                  tags=["LIVE", "MCP"], href=f"{GH}IITRNEXUS"),
             dict(id="canopy", title="Canopy", kicker="DEV TOOL \u00b7 GITHUB API",
                  body="Maps a repository\u2019s Python and JS/TS imports through the GitHub API. No cloning, no setup.",
                  tags=["LIVE"], href=f"{GH}CANOPY-GDSC-IITR"),
         ]),
]


def x(s):
    return escape(s, {'"': "&quot;"})


def svg(w, h, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="{FONT}">\n<defs>\n{defs}\n</defs>\n{body}\n</svg>\n')


def disperse(fid, seed, dur, peak, hold, begin=0.0, freq=0.8):
    """Text shatters into dust at `peak`, reassembles to crisp, holds, then shatters again."""
    a, b = hold
    return (f'<filter id="{fid}" x="-20%" y="-80%" width="140%" height="260%" color-interpolation-filters="sRGB">'
            f'<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="2" seed="{seed}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="0" xChannelSelector="R" yChannelSelector="G">'
            f'<animate attributeName="scale" values="{peak};0;0;{peak}" keyTimes="0;{a};{b};1" dur="{dur}s" '
            f'begin="{begin}s" repeatCount="indefinite" calcMode="spline" '
            f'keySplines="0.15 0.85 0.3 1;0 0 1 1;0.7 0 0.85 0.15"/>'
            f'</feDisplacementMap></filter>')


def fade(dur, hold, begin=0.0):
    a, b = hold
    return (f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;{a * 0.8:.3f};{b};1" '
            f'dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>')


def ghost_fade(dur, hold, begin=0.0, peak=0.9):
    """Coloured dust that shows while the text is scattered and fades as it lands."""
    a, b = hold
    k = [0, a * 0.35, a, b, b + (1 - b) * 0.6, 1]
    return (f'<animate attributeName="opacity" values="0;{peak};0;0;{peak};0" '
            f'keyTimes="{";".join(f"{v:.3f}" for v in k)}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>')


def flow_gradient(gid, acc, span=400, dur=6):
    stops = "".join(f'<stop offset="{o}" stop-color="{c}"/>'
                    for o, c in zip((0, .25, .5, .75, 1), acc + [acc[0]]))
    return (f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{span}" y2="0" '
            f'spreadMethod="repeat">{stops}<animateTransform attributeName="gradientTransform" type="translate" '
            f'values="0 0;{span} 0" dur="{dur}s" repeatCount="indefinite"/></linearGradient>')


def dust(rnd, n, box, acc, rise=(60, 120), size=(0.8, 2.2), peak=0.75):
    x0, y0, x1, y1 = box
    out = []
    for _ in range(n):
        cx, cy = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        r = rnd.uniform(*size)
        dur = rnd.uniform(5, 10)
        beg = -rnd.uniform(0, dur)
        dx, dy = rnd.uniform(-35, 35), -rnd.uniform(*rise)
        out.append(
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.2f}" fill="{rnd.choice(acc)}" opacity="0">'
            f'<animate attributeName="opacity" values="0;{peak};0" dur="{dur:.2f}s" begin="{beg:.2f}s" repeatCount="indefinite"/>'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;{dx:.1f} {dy:.1f}" '
            f'dur="{dur:.2f}s" begin="{beg:.2f}s" repeatCount="indefinite"/></circle>')
    return "\n".join(out)


def turn_keys(i, n=4, edge=0.03):
    """keyTimes/values that switch item i on for its 1/n slice of the loop."""
    s, e = i / n, (i + 1) / n
    pts = [(0, 0), (s, 0), (s + edge, 1), (e - edge, 1), (e, 0), (1, 0)]
    clean = []
    for t, v in pts:
        if clean and abs(t - clean[-1][0]) < 1e-9:
            clean[-1] = (t, v)
        else:
            clean.append((t, v))
    return ";".join(f"{t:.3f}" for t, _ in clean), [v for _, v in clean]


# ---------------------------------------------------------------- header
def header(t):
    acc, D, hold = t["acc"], 10, (0.16, 0.86)
    rnd = random.Random(11)
    defs = [disperse("dz", 3, D, 150, hold)]
    defs += [disperse(f"dz{i}", 21 + i * 7, D, 280, hold, freq=0.95) for i in range(4)]
    defs.append(
        f'<linearGradient id="sh" x1="0" y1="0" x2="1" y2="0" gradientTransform="translate(-1 0)">'
        f'<stop offset="0" stop-color="{t["ink"]}"/><stop offset=".42" stop-color="{t["ink"]}"/>'
        f'<stop offset=".5" stop-color="{acc[0]}"/><stop offset=".58" stop-color="{t["ink"]}"/>'
        f'<stop offset="1" stop-color="{t["ink"]}"/>'
        f'<animateTransform attributeName="gradientTransform" type="translate" values="-1 0;-1 0;1 0;1 0" '
        f'keyTimes="0;0.3;0.62;1" dur="{D}s" repeatCount="indefinite"/></linearGradient>')
    defs.append(flow_gradient("flow", acc))

    name = ('<text x="66" y="158" font-size="66" font-weight="700" letter-spacing="2">THARUN</text>'
            '<text x="66" y="226" font-size="66" font-weight="700" letter-spacing="2">RATHOD</text>')
    ghosts = "\n".join(
        f'<g filter="url(#dz{i})" fill="{c}" opacity="0" transform="translate({dx} {dy})">{name}'
        f'{ghost_fade(D, hold)}</g>'
        for i, (c, dx, dy) in enumerate(zip(acc, (-4, 4, -3, 3), (-3, 2, 3, -2))))

    tracks = []
    for i, label in enumerate(["FOUNDER\u2019S OFFICE", "PRODUCT", "AI RESEARCH", "ENGINEERING"]):
        y = 112 + i * 36
        keys, on = turn_keys(i)
        fills = ";".join(acc[i] if v else t["mute"] for v in on)
        ops = ";".join("1" if v else "0.45" for v in on)
        tracks.append(
            f'<rect x="914" y="{y - 13}" width="14" height="14" fill="{acc[i]}" opacity="0.45">'
            f'<animate attributeName="opacity" values="{ops}" keyTimes="{keys}" dur="{D}s" repeatCount="indefinite"/></rect>'
            f'<text x="900" y="{y}" fill="{t["mute"]}" font-size="20" letter-spacing="1" text-anchor="end">{x(label)}'
            f'<animate attributeName="fill" values="{fills}" keyTimes="{keys}" dur="{D}s" repeatCount="indefinite"/></text>')

    body = f'''<rect width="1000" height="300" fill="{t["bg"]}"/>
<g stroke="{t["faint"]}" stroke-width="1">
<line x1="0" y1="56" x2="1000" y2="56"/><line x1="40" y1="56" x2="40" y2="246"/><line x1="960" y1="56" x2="960" y2="246"/>
</g>
{dust(rnd, 42, (60, 90, 940, 250), acc)}
<circle cx="46" cy="31" r="4" fill="{t["live"]}"/>
<circle cx="46" cy="31" r="4" fill="none" stroke="{t["live"]}" stroke-width="1.5">
<animate attributeName="r" values="4;11" dur="2s" repeatCount="indefinite"/>
<animate attributeName="opacity" values="0.8;0" dur="2s" repeatCount="indefinite"/></circle>
<text x="60" y="36" fill="{t["mute"]}" font-size="13" letter-spacing="2">OPEN TO WORK</text>
<text x="960" y="36" fill="{t["mute"]}" font-size="13" letter-spacing="2" text-anchor="end">REMOTE \u00b7 BANGALORE \u00b7 HYDERABAD</text>
{"".join(f'<rect x="{66 + i * 18}" y="80" width="14" height="14" fill="{c}"/>' for i, c in enumerate(acc))}
{ghosts}
<g filter="url(#dz)" fill="url(#sh)">{name}{fade(D, hold)}</g>
{"".join(tracks)}
<rect x="0" y="245" width="1000" height="2" fill="url(#flow)"/>
<text x="40" y="278" fill="{t["mute"]}" font-size="13" letter-spacing="2">FOUNDER \u00b7 EDCORE</text>
<text x="960" y="278" fill="{t["mute"]}" font-size="13" letter-spacing="2" text-anchor="end">IIT ROORKEE \u00b7 EE \u201927</text>'''
    return svg(1000, 300, body, "\n".join(defs))


# ---------------------------------------------------------------- track banner
def banner(t, i, tr):
    c, D, hold, beg = t["acc"][i], 12, (0.12, 0.9), i * 1.4
    defs = [disperse("bz", 40 + i, D, 120, hold, beg),
            disperse("bg", 60 + i, D, 240, hold, beg, freq=0.95),
            f'<linearGradient id="comet" x1="0" x2="1"><stop offset="0" stop-color="{c}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{c}"/></linearGradient>']
    title = (f'<text x="0" y="84" font-size="44" font-weight="700" letter-spacing="2">'
             f'{x(tr["name"].upper())}</text>')
    body = f'''<rect x="0" y="17" width="12" height="12" fill="{c}"/>
<text x="22" y="28" font-size="13" letter-spacing="3"><tspan fill="{c}" font-weight="700">0{i + 1}</tspan><tspan fill="{t["mute"]}"> / 04</tspan></text>
<g filter="url(#bg)" fill="{c}" opacity="0" transform="translate(-3 2)">{title}{ghost_fade(D, hold, beg)}</g>
<g filter="url(#bz)" fill="{t["ink"]}">{title}{fade(D, hold, beg)}</g>
<text x="1000" y="82" fill="{t["mute"]}" font-size="13" letter-spacing="2" text-anchor="end">{x(tr["tagline"])}</text>
<rect x="0" y="104" width="1000" height="1" fill="{t["faint"]}"/>
<rect x="0" y="103" width="48" height="3" fill="{c}"/>
<rect x="-220" y="103" width="220" height="3" fill="url(#comet)">
<animate attributeName="x" values="-220;-220;1000" keyTimes="0;0.35;1" dur="5s" begin="{beg}s" repeatCount="indefinite"/></rect>'''
    return svg(1000, 120, body, "\n".join(defs))


# ---------------------------------------------------------------- project card
def card(t, i, n, cd):
    c = t["acc"][i]
    lines = textwrap.wrap(cd["body"], 44)
    assert len(lines) <= 3, (cd["id"], lines)
    assert len(cd["title"]) <= 26, cd["title"]
    defs = (f'<clipPath id="k"><rect width="460" height="224" rx="14"/></clipPath>'
            f'<linearGradient id="sw" x1="0" x2="1"><stop offset="0" stop-color="{c}" stop-opacity="0"/>'
            f'<stop offset=".5" stop-color="{c}" stop-opacity="0.16"/><stop offset="1" stop-color="{c}" stop-opacity="0"/>'
            f'</linearGradient>')
    pills, px = [], 28
    for tag in cd["tags"]:
        w = len(tag) * 7.6 + 20
        pills.append(f'<rect x="{px}" y="182" width="{w:.0f}" height="22" rx="11" fill="{c}" fill-opacity="0.1" '
                     f'stroke="{c}" stroke-opacity="0.5"/>'
                     f'<text x="{px + w / 2:.0f}" y="197" fill="{c}" font-size="11" letter-spacing="1" '
                     f'text-anchor="middle">{x(tag)}</text>')
        px += w + 8
    text = "".join(f'<text x="28" y="{112 + k * 22}" fill="{t["mute"]}" font-size="15">{x(s)}</text>'
                   for k, s in enumerate(lines))
    body = f'''<g clip-path="url(#k)">
<rect width="460" height="224" fill="{t["card"]}"/>
<rect x="-260" y="-30" width="200" height="290" fill="url(#sw)" transform="skewX(-18)">
<animate attributeName="x" values="-260;-260;700" keyTimes="0;0.55;1" dur="8s" begin="{n * 1.3:.1f}s" repeatCount="indefinite"/></rect>
<rect width="5" height="224" fill="{c}"><animate attributeName="opacity" values="0.55;1;0.55" dur="4s" begin="{n * 0.5:.1f}s" repeatCount="indefinite"/></rect>
</g>
<rect x="0.5" y="0.5" width="459" height="223" rx="13.5" fill="none" stroke="{t["line"]}"/>
<text x="28" y="42" fill="{c}" font-size="12" letter-spacing="2">{x(cd["kicker"])}</text>
<text x="432" y="44" fill="{t["mute"]}" font-size="18" text-anchor="end">\u2197</text>
<text x="28" y="80" fill="{t["ink"]}" font-size="24" font-weight="700">{x(cd["title"])}</text>
{text}
{"".join(pills)}'''
    return svg(460, 224, body, defs)


# ---------------------------------------------------------------- footer
def footer(t):
    acc, D, hold = t["acc"], 12, (0.12, 0.9)
    rnd = random.Random(5)
    defs = [disperse("fz", 9, D, 130, hold), disperse("fg", 13, D, 260, hold, freq=0.95), flow_gradient("flow", acc)]
    cta = ('<text x="500" y="88" font-size="40" font-weight="700" letter-spacing="2" text-anchor="middle">'
           'LET\u2019S BUILD SOMETHING REAL.</text>')
    body = f'''<rect x="0" y="8" width="1000" height="2" fill="url(#flow)"/>
{dust(rnd, 26, (120, 40, 880, 150), acc, rise=(40, 80))}
<g filter="url(#fg)" fill="{acc[0]}" opacity="0" transform="translate(-3 2)">{cta}{ghost_fade(D, hold)}</g>
<g filter="url(#fz)" fill="{t["ink"]}">{cta}{fade(D, hold)}</g>
<text x="500" y="126" fill="{t["mute"]}" font-size="13" letter-spacing="2" text-anchor="middle">OPEN TO FOUNDER\u2019S OFFICE, PRODUCT AND AI RESEARCH ROLES</text>
<text x="500" y="150" fill="{t["mute"]}" font-size="13" letter-spacing="2" text-anchor="middle">REMOTE \u00b7 BANGALORE \u00b7 HYDERABAD</text>'''
    return svg(1000, 170, body, "\n".join(defs))


# ---------------------------------------------------------------- README
def pic(path, alt, width="100%"):
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{RAW}{path}-dark.svg">'
            f'<source media="(prefers-color-scheme: light)" srcset="{RAW}{path}-light.svg">'
            f'<img src="{RAW}{path}-dark.svg" width="{width}" alt="{x(alt)}"></picture>')


def readme():
    out = [
        pic("header", "Tharun Rathod. Founder's Office, Product, AI Research, Engineering. "
                      "IIT Roorkee, EE '27. Open to work: remote, Bangalore or Hyderabad."),
        "",
        "<br>",
        "",
        f'''<table>
  <tr>
    <td width="200" align="center" valign="top">
      <img src="{RAW}avatar.gif" width="170" alt="Portrait of Tharun Rathod">
      <br><br>
      <sub><b>THARUN RATHOD</b><br>IIT ROORKEE · EE '27</sub>
    </td>
    <td valign="top">
      <b>I take ideas from zero to real.</b><br><br>
      I founded <a href="https://edcore.tech">Edcore</a>, an education platform for Indian students, and run it end to end: the problem, the product, the code, the growth and the investor deck. I pitch ideas to the people who can back them, from investors at TiDES to the makers of Bro Code. When the problem is hard, I research it and build the software myself.<br><br>
      <b>NOW</b><br>
      Open to Founder's Office, Product and AI Research roles. Remote, Bangalore or Hyderabad.<br><br>
      <b>LINKS</b><br>
      <a href="{SITE}">Portfolio</a> ↗ · <a href="https://www.linkedin.com/in/tharun-rathod">LinkedIn</a> ↗ · <a href="https://edcore.tech">Edcore</a> ↗ · <a href="{SITE}/Tharun_Rathod_Resume_Founders_Office.pdf">Résumé</a> ↗
    </td>
  </tr>
</table>''',
    ]
    for i, tr in enumerate(TRACKS):
        out += ["", "<br>", "", f'<a href="{SITE}/#{tr["slug"]}">'
                f'{pic(f"banners/{tr["slug"]}", f"{tr["name"]}: {tr["tagline"].capitalize()}")}</a>', ""]
        cells = [f'<a href="{cd["href"]}">{pic(f"cards/{cd["id"]}", f"{cd["title"]}: {cd["body"]}", "49%")}</a>'
                 for cd in tr["cards"]]
        out += ['<p align="center">'] + [" ".join(cells[k:k + 2]) + ("<br>" if k + 2 < len(cells) else "")
                                         for k in range(0, len(cells), 2)] + ["</p>", ""]
        also = " · ".join(f'<a href="{h}">{x(n)}</a>' for n, h in tr["also"])
        out.append(f'<p align="center"><sub>ALSO: {also} · <a href="{SITE}/#{tr["slug"]}">'
                   f'ALL {x(tr["name"].upper())} WORK ↗</a></sub></p>')
    out += [
        "", "<br>", "",
        f'<picture><source media="(prefers-color-scheme: dark)" srcset="{SNAKE}snake-dark.svg">'
        f'<source media="(prefers-color-scheme: light)" srcset="{SNAKE}snake-light.svg">'
        f'<img src="{SNAKE}snake-dark.svg" width="100%" alt="Contribution graph, eaten by a snake"></picture>',
        "", "<br>", "",
        pic("footer", "Let's build something real. Open to Founder's Office, Product and AI Research roles."),
        "",
        '<div align="center">',
        "",
        f'<a href="{SITE}">tharunrathod.me</a> ↗ · <a href="https://www.linkedin.com/in/tharun-rathod">LinkedIn</a> ↗ · '
        f'<a href="{SITE}/contact">Contact</a> ↗ · <a href="{SITE}/Tharun_Rathod_Resume_Founders_Office.pdf">Résumé</a> ↗',
        "",
        "</div>",
        "",
    ]
    return "\n".join(out)


def main():
    for d in ("banners", "cards"):
        (ASSETS / d).mkdir(parents=True, exist_ok=True)
    w = lambda p, s: (ASSETS / p).write_text(s, encoding="utf-8", newline="\n")
    for mode, t in THEMES.items():
        w(f"header-{mode}.svg", header(t))
        w(f"footer-{mode}.svg", footer(t))
        n = 0
        for i, tr in enumerate(TRACKS):
            w(f"banners/{tr['slug']}-{mode}.svg", banner(t, i, tr))
            for cd in tr["cards"]:
                w(f"cards/{cd['id']}-{mode}.svg", card(t, i, n, cd))
                n += 1
    (ROOT / "README.md").write_text(readme(), encoding="utf-8", newline="\n")
    print("built", sum(1 for _ in ASSETS.rglob("*.svg")), "svgs")


if __name__ == "__main__":
    main()

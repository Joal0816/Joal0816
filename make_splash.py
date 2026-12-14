import base64, pathlib

root = pathlib.Path(__file__).parent
avatar = root / "avatar.jpg"
AV = "data:image/jpeg;base64," + base64.b64encode(avatar.read_bytes()).decode()

SANS = "ui-sans-serif,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

WORKS = ["ARUGA", "AGAPAI", "ODDJOBS", "UNICHAT", "MIOW", "S.L.I.D.E.", "O.I.N.K.", "EDUCCTV"]


def ticker(t, y=404):
    x, parts = 72, []
    for w in WORKS:
        parts.append(
            f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="12" '
            f'letter-spacing="1.8" fill="{t["work"]}">{w}</text>'
        )
        x += round(len(w) * 9.0) + 60
    return "\n    ".join(parts)


def build(t):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="440" viewBox="0 0 1280 440" role="img"
     aria-label="Joseph Vergara — BS Computer Applications, MSU-IIT. Selected work: ARUGA, AgapAI, OddJobs, UNICHAT, MIOW, S.L.I.D.E., O.I.N.K., EduCCTV.">
  <defs>
    <linearGradient id="foil" x1="0" y1="0" x2="0.25" y2="1">
      <stop offset="0" stop-color="{t['foil_a']}"/>
      <stop offset="0.55" stop-color="{t['foil_b']}"/>
      <stop offset="1" stop-color="{t['foil_c']}"/>
    </linearGradient>
    <linearGradient id="ring" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['foil_a']}"/>
      <stop offset="0.55" stop-color="{t['foil_b']}"/>
      <stop offset="1" stop-color="{t['cyan']}"/>
    </linearGradient>
    <linearGradient id="hair" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['ink']}" stop-opacity="0.16"/>
      <stop offset="0.5" stop-color="{t['ink']}" stop-opacity="0.07"/>
      <stop offset="1" stop-color="{t['ink']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="cardSheen" x1="0" y1="0" x2="0.55" y2="1">
      <stop offset="0" stop-color="#ffffff" stop-opacity="{t['sheen_op']}"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="glowA">
      <stop offset="0" stop-color="{t['glow']}" stop-opacity="{t['glow_op']}"/>
      <stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowC">
      <stop offset="0" stop-color="{t['cyan']}" stop-opacity="{t['glow_op2']}"/>
      <stop offset="1" stop-color="{t['cyan']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="avaGlow">
      <stop offset="0" stop-color="{t['foil_b']}" stop-opacity="0.22"/>
      <stop offset="1" stop-color="{t['foil_b']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M32 0 H0 V32" fill="none" stroke="{t['ink']}" stroke-opacity="{t['grid_op']}" stroke-width="1"/>
    </pattern>
    <filter id="grain" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" stitchTiles="stitch"/>
      <feColorMatrix type="saturate" values="0"/>
    </filter>
    <clipPath id="card"><rect x="876" y="64" width="332" height="272" rx="18"/></clipPath>
    <clipPath id="av"><circle cx="952" cy="140" r="46"/></clipPath>
  </defs>

  <rect width="1280" height="440" fill="{t['bg']}"/>
  <rect width="1280" height="440" fill="url(#grid)"/>
  <circle cx="1150" cy="-30" r="420" fill="url(#glowA)"/>
  <circle cx="90" cy="470" r="360" fill="url(#glowC)"/>
  <rect width="1280" height="440" filter="url(#grain)" opacity="{t['grain_op']}"/>

  <!-- frame -->
  <rect x="16.5" y="16.5" width="1247" height="407" rx="20" fill="none" stroke="{t['ink']}" stroke-opacity="{t['frame_op']}"/>
  <path d="M16 56 V34 a18 18 0 0 1 18 -18 h22" fill="none" stroke="{t['foil_b']}" stroke-opacity="0.7" stroke-width="2"/>
  <path d="M1264 384 v22 a18 18 0 0 1 -18 18 h-22" fill="none" stroke="{t['cyan']}" stroke-opacity="0.55" stroke-width="2"/>

  <!-- eyebrow -->
  <rect x="72" y="82" width="7" height="7" fill="{t['foil_b']}"/>
  <text x="90" y="90" font-family="{MONO}" font-size="10.5" letter-spacing="4" fill="{t['muted']}">PROFILE / {t['year']}</text>

  <!-- name -->
  <text x="70" y="186" font-family="{SANS}" font-size="96" font-weight="700" letter-spacing="-3.5" fill="{t['ink']}">JOSEPH</text>
  <text x="70" y="278" font-family="{SANS}" font-size="96" font-weight="700" letter-spacing="-3.5" fill="url(#foil)">VERGARA</text>

  <rect x="72" y="302" width="196" height="1" fill="url(#hair)"/>
  <text x="72" y="330" font-family="{MONO}" font-size="13" letter-spacing="0.2" fill="{t['body']}">BS Computer Applications · MSU-IIT</text>
  <text x="72" y="356" font-family="{MONO}" font-size="10.5" letter-spacing="3" fill="{t['dim']}">EDGE AI&#160;&#160;&#160;EMBEDDED&#160;&#160;&#160;FULL-STACK&#160;&#160;&#160;PRODUCT</text>

  <!-- ticker -->
  <rect x="72" y="376" width="1136" height="1" fill="{t['ink']}" fill-opacity="{t['frame_op']}"/>
  <text x="72" y="404+" font-family="{MONO}" font-size="0" fill="none"></text>
  {ticker(t)}
  <text x="1208" y="370" text-anchor="end" font-family="{MONO}" font-size="9.5" letter-spacing="2.6" fill="{t['foil_b']}">SELECTED WORK</text>

  <!-- identity card -->
  <g>
    <rect x="876" y="64" width="332" height="272" rx="18" fill="{t['card']}"/>
    <g clip-path="url(#card)"><rect x="876" y="64" width="332" height="272" fill="url(#cardSheen)"/></g>
    <rect x="876.5" y="64.5" width="331" height="271" rx="18" fill="none" stroke="{t['ink']}" stroke-opacity="{t['card_stroke_op']}"/>

    <circle cx="952" cy="140" r="86" fill="url(#avaGlow)"/>
    <circle cx="952" cy="140" r="53" fill="none" stroke="{t['ink']}" stroke-opacity="0.12"/>
    <circle cx="952" cy="140" r="47.5" fill="none" stroke="url(#ring)" stroke-width="1.6"/>
    <image x="906" y="94" width="92" height="92" href="{AV}" clip-path="url(#av)"/>

    <text x="1022" y="130" font-family="{SANS}" font-size="18" font-weight="600" fill="{t['ink']}">Joseph Vergara</text>
    <text x="1022" y="152" font-family="{MONO}" font-size="12.5" fill="{t['body']}">@Joal0816</text>
    <text x="1022" y="173" font-family="{MONO}" font-size="11" fill="{t['dim']}">he/him · Philippines · UTC+8</text>

    <line x1="904" y1="200" x2="1180" y2="200" stroke="{t['ink']}" stroke-opacity="0.1"/>

    <text x="904" y="226" font-family="{MONO}" font-size="9.5" letter-spacing="2.6" fill="{t['dim']}">NOW</text>
    <text x="904" y="248" font-family="{SANS}" font-size="13.5" fill="{t['ink']}">AgapAI · OddJobs · ARUGA</text>

    <text x="904" y="278" font-family="{MONO}" font-size="9.5" letter-spacing="2.6" fill="{t['dim']}">SITE</text>
    <text x="904" y="300" font-family="{MONO}" font-size="12.5" fill="{t['body']}">joalvergs.tech</text>
  </g>
</svg>
'''


dark = dict(
    year="2026",
    bg="#05060a", ink="#f5f7fb", body="#aab2c0", muted="#7c8496", dim="#5f6779", work="#9aa3b4",
    grid_op="0.028", grain_op="0.045", frame_op="0.10", card_stroke_op="0.14", sheen_op="0.05",
    foil_a="#ffd9a0", foil_b="#ff8a1e", foil_c="#ff4d05",
    cyan="#67e8f9", glow="#ff6a00", glow_op="0.20", glow_op2="0.10",
    card="#0a0d13",
)

light = dict(
    year="2026",
    bg="#fafaf9", ink="#0c1017", body="#495364", muted="#69717f", dim="#838b99", work="#4d5666",
    grid_op="0.05", grain_op="0.035", frame_op="0.13", card_stroke_op="0.1", sheen_op="0.0",
    foil_a="#c2410c", foil_b="#e8590c", foil_c="#f97316",
    cyan="#0e7490", glow="#ff8a3c", glow_op="0.20", glow_op2="0.10",
    card="#ffffff",
)

assets = root / "assets"
assets.mkdir(exist_ok=True)
(assets / "splash-dark.svg").write_text(build(dark), encoding="utf-8")
(assets / "splash-light.svg").write_text(build(light), encoding="utf-8")
for f in ("splash-dark.svg", "splash-light.svg"):
    print(f, (assets / f).stat().st_size)

import base64, pathlib

root = pathlib.Path(__file__).parent
av = base64.b64encode((root / "avatar.jpg").read_bytes()).decode()
AV = f"data:image/jpeg;base64,{av}"

FONT_SANS = "ui-sans-serif,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
FONT_MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

def chips(items, x, y, theme):
    out, cx = [], x
    for label in items:
        w = round(len(label) * 7.0 + 2 * 14)  # 11.5px mono, ~0.61em + padding
        out.append(
            f'<rect x="{cx}" y="{y}" width="{w}" height="30" rx="15" '
            f'fill="{theme["chip_fill"]}" stroke="{theme["chip_stroke"]}"/>'
            f'<text x="{cx + w/2:.1f}" y="{y + 19.5}" text-anchor="middle" '
            f'font-family="{FONT_MONO}" font-size="11.5" letter-spacing="1.3" '
            f'fill="{theme["chip_text"]}">{label}</text>'
        )
        cx += w + 10
    return "\n    ".join(out)

def build(theme):
    t = theme
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="360" viewBox="0 0 1280 360" role="img"
     aria-label="Joseph Vergara — BS Computer Applications, MSU-IIT. Edge AI, embedded systems, web.">
  <defs>
    <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1.3" fill="{t['ink']}" fill-opacity="{t['dot_op']}"/>
    </pattern>
    <linearGradient id="amber" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['amber_a']}"/>
      <stop offset="1" stop-color="{t['amber_b']}"/>
    </linearGradient>
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['amber_a']}" stop-opacity="0.95"/>
      <stop offset="0.5" stop-color="{t['amber_b']}" stop-opacity="0.6"/>
      <stop offset="1" stop-color="{t['cyan']}" stop-opacity="0.65"/>
    </linearGradient>
    <radialGradient id="glow_amber">
      <stop offset="0" stop-color="{t['glow_amber']}" stop-opacity="{t['glow_op']}"/>
      <stop offset="1" stop-color="{t['glow_amber']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow_cyan">
      <stop offset="0" stop-color="{t['cyan']}" stop-opacity="{t['glow_op2']}"/>
      <stop offset="1" stop-color="{t['cyan']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="sheen" x1="0" y1="0" x2="0.7" y2="1">
      <stop offset="0" stop-color="{t['sheen']}" stop-opacity="0.10"/>
      <stop offset="0.55" stop-color="{t['sheen']}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="card"><rect x="872" y="56" width="344" height="248" rx="18"/></clipPath>
    <clipPath id="avatar"><circle cx="932" cy="142" r="44"/></clipPath>
  </defs>

  <rect width="1280" height="360" fill="{t['bg']}"/>
  <rect width="1280" height="360" fill="url(#dots)"/>
  <circle cx="1180" cy="20" r="330" fill="url(#glow_amber)"/>
  <circle cx="40" cy="380" r="300" fill="url(#glow_cyan)"/>

  <!-- identity block -->
  <rect x="64" y="43" width="4" height="14" fill="url(#amber)"/>
  <text x="80" y="55" font-family="{FONT_MONO}" font-size="12" letter-spacing="4.5" fill="{t['muted']}">SPLASH · GITHUB PROFILE</text>

  <text x="64" y="122" font-family="{FONT_SANS}" font-size="74" font-weight="700" letter-spacing="-1.5" fill="{t['ink']}">JOSEPH</text>
  <text x="64" y="198" font-family="{FONT_SANS}" font-size="74" font-weight="700" letter-spacing="-1.5" fill="url(#amber)">VERGARA</text>

  <text x="65" y="240" font-family="{FONT_MONO}" font-size="15" letter-spacing="0.4" fill="{t['body']}">BS Computer Applications · MSU-IIT</text>

  {chips(["EDGE AI", "EMBEDDED / RTOS", "FULL-STACK", "AUTOMATION"], 64, 262, t)}

  <!-- meta row -->
  <text x="64" y="334" font-family="{FONT_MONO}" font-size="12" fill="{t['dim']}">joalvergs.tech</text>
  <circle cx="166" cy="330" r="2" fill="{t['dot_sep']}"/>
  <text x="178" y="334" font-family="{FONT_MONO}" font-size="12" fill="{t['dim']}">github.com/Joal0816</text>
  <circle cx="332" cy="330" r="2" fill="{t['dot_sep']}"/>
  <text x="344" y="334" font-family="{FONT_MONO}" font-size="12" fill="{t['dim']}">Philippines · UTC+8</text>

  <!-- holo card -->
  <g>
    <rect x="872" y="56" width="344" height="248" rx="18" fill="{t['card']}" stroke="{t['card_stroke']}"/>
    <g clip-path="url(#card)">
      <rect x="872" y="56" width="344" height="248" fill="url(#sheen)"/>
    </g>
    <rect x="872" y="56" width="344" height="248" rx="18" fill="none" stroke="url(#edge)" stroke-width="1.4"/>

    <!-- corner brackets -->
    <path d="M1216 92 v-22 a14 14 0 0 0 -14 -14 h-22" fill="none" stroke="{t['cyan']}" stroke-opacity="0.75" stroke-width="2.2"/>
    <path d="M872 268 v22 a14 14 0 0 0 14 14 h22" fill="none" stroke="{t['amber_b']}" stroke-opacity="0.75" stroke-width="2.2"/>

    <circle cx="932" cy="142" r="48" fill="none" stroke="url(#edge)" stroke-width="1.6"/>
    <image x="888" y="98" width="88" height="88" href="{AV}" clip-path="url(#avatar)"/>

    <text x="998" y="132" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="{t['ink']}">Joseph Vergara</text>
    <text x="998" y="156" font-family="{FONT_MONO}" font-size="13" fill="{t['body']}">@Joal0816</text>
    <text x="998" y="178" font-family="{FONT_MONO}" font-size="11.5" fill="{t['dim']}">he/him · Philippines</text>

    <line x1="900" y1="204" x2="1188" y2="204" stroke="{t['card_stroke']}" stroke-width="1"/>

    <text x="900" y="228" font-family="{FONT_MONO}" font-size="10" letter-spacing="2" fill="{t['dim']}">FOCUS</text>
    <text x="900" y="252" font-family="{FONT_SANS}" font-size="14" fill="{t['ink']}">Edge AI · Embedded · Web</text>
    <text x="900" y="280" font-family="{FONT_MONO}" font-size="11" fill="{t['body']}">C · C++ · TypeScript · Python</text>
  </g>
</svg>
'''

dark = dict(
    bg="#080a0f", ink="#f4f6fb", body="#a6aebd", muted="#7d8598", dim="#666e80",
    dot_op="0.055", dot_sep="#3a4252",
    amber_a="#ffb020", amber_b="#ff5f1f", cyan="#67e8f9",
    glow_amber="#ff7a1a", glow_op="0.26", glow_op2="0.10",
    sheen="#ffffff",
    card="#0d1016", card_stroke="#1b212c",
    chip_fill="#0e1117", chip_stroke="#232935", chip_text="#c3cad8",
)

light = dict(
    bg="#fbfbfd", ink="#0f131a", body="#4f5a6b", muted="#6b7484", dim="#7b8494",
    dot_op="0.05", dot_sep="#c9cfda",
    amber_a="#c2410c", amber_b="#ea580c", cyan="#0e7490",
    glow_amber="#ff9a4d", glow_op="0.22", glow_op2="0.10",
    sheen="#ffffff",
    card="#ffffff", card_stroke="#e2e6ee",
    chip_fill="#f3f5f9", chip_stroke="#dfe4ec", chip_text="#39424f",
)

assets = root / "assets"
assets.mkdir(exist_ok=True)
(assets / "splash-dark.svg").write_text(build(dark), encoding="utf-8")
(assets / "splash-light.svg").write_text(build(light), encoding="utf-8")
print("dark", (assets / "splash-dark.svg").stat().st_size, "light", (assets / "splash-light.svg").stat().st_size)

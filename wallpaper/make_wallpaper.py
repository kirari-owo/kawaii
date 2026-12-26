"""Wallpaper: a lop-eared bunny and Clawd sitting together on a hill at dusk.
Writes SVGs and renders PNGs (desktop 2560x1440, phone 1290x2796) with Playwright."""
import os, random, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))

ORANGE, ORANGE_D, EYE = "#D97757", "#BF6246", "#1E1814"
LINE = "#6B5248"


def clawd(x, feet_y, U):
    """Pixel Clawd, matching make_clawd.py: grid 12 wide x 8 tall, feet at feet_y."""
    def R(u0, v0, u1, v1, c, extra=""):
        return (f'<rect x="{x + u0 * U:.1f}" y="{feet_y - (8 - v0) * U:.1f}" '
                f'width="{(u1 - u0) * U:.1f}" height="{(v1 - v0) * U:.1f}" fill="{c}" {extra}/>')
    s = []
    for lu in (2, 4, 7, 9):
        s.append(R(lu, 6, lu + 1, 8, ORANGE))
    s.append(R(1, 0, 11, 6, ORANGE))
    s.append(R(1, 5.6, 11, 6, ORANGE_D))
    s.append(R(0, 3, 1, 4, ORANGE))
    # left arm stretched out sideways to touch the bunny's floppy ear
    s.append(R(-2.0, 3, 1, 4, ORANGE))
    s.append(R(11, 3, 12, 4, ORANGE))
    # eyes, with happy blush
    for eu in (3, 8):
        s.append(R(eu, 1, eu + 1, 3, EYE))
    for bu in (1.8, 8.9):
        s.append(R(bu, 3.3, bu + 1.3, 3.9, "#F2A08E", 'opacity=".85"'))
    return "\n".join(s)


BUNNY = [  # 17 x 15 cells (S = shade, D = paws), same pixel grid as Clawd
    "......WWEWW......",
    "...EEWWWWWWWEE...",
    ".EEEEWWWWWWWEEEE.",
    ".EPPEWWWWWWWEPPE.",
    ".EPPEWKWWWKWEPPE.",
    ".EPPEWKWWWKWEPPE.",
    ".EPPEBWWNWWBEPPE.",
    ".EPPEWWWMWWWEPPE.",
    "..EEESWWWWWSEEE..",
    "....SSSSGSSSS....",
    "...WWWWWCWWWWW...",
    "...WWWDDCDDWWWT..",
    "...WWWWWCWWWWWTT.",
    "...WWWWWWWWWWWTT.",
    "..SSSSWWWWWSSSS..",
]
BUNNY_C = dict(W="#FFF8EF", S="#EAD8C4", D="#DCC1A6", M="#B9776C", E="#E2B58C", P="#F4B6B0", K=EYE, B="#F2A08E",
               N="#EE8A93", C="#F08A3C", G="#6DAA5C", T="#FFFFFF")


def bunny(x, feet_y, U):
    """Pixel lop-eared bunny; (x, feet_y) = left edge of the grid, bottom of the feet."""
    top = feet_y - len(BUNNY) * U
    s = []
    for r, row in enumerate(BUNNY):
        c = 0
        while c < len(row):          # merge runs of one colour into a single rect (no seams)
            ch = row[c]; e = c
            while e < len(row) and row[e] == ch: e += 1
            if ch != ".":
                op = ' opacity=".85"' if ch == "B" else ""
                s.append(f'<rect x="{x + c * U:.1f}" y="{top + r * U:.1f}" width="{(e - c) * U + .5:.1f}" '
                         f'height="{U + .5:.1f}" fill="{BUNNY_C[ch]}"{op}/>')
            c = e
    return "\n".join(s)


def heart(x, y, s, c="#F28B9B", op=1.0):
    return (f'<path transform="translate({x},{y}) scale({s})" opacity="{op}" fill="{c}" '
            'd="M0,30 C-40,0 -40,-30 -20,-35 C-8,-38 0,-28 0,-20 C0,-28 8,-38 20,-35 C40,-30 40,0 0,30 Z"/>')


def sparkle(x, y, r, c="#FFF6D8", op=.9):
    return (f'<path transform="translate({x},{y})" fill="{c}" opacity="{op}" '
            f'd="M0,{-r} Q{r*.18},{-r*.18} {r},0 Q{r*.18},{r*.18} 0,{r} Q{-r*.18},{r*.18} {-r},0 Q{-r*.18},{-r*.18} 0,{-r} Z"/>')


def cloud(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="#FFF9F3" opacity=".85">'
            '<ellipse cx="0" cy="0" rx="120" ry="44"/><circle cx="-40" cy="-30" r="50"/>'
            '<circle cx="35" cy="-42" r="62"/><circle cx="90" cy="-10" r="40"/></g>')


def flower(x, y, s, c):
    petals = "".join(f'<ellipse cx="0" cy="-11" rx="7" ry="11" transform="rotate({a})" fill="{c}"/>' for a in range(0, 360, 72))
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,0 l0,38" stroke="#7FAF6E" stroke-width="4"/>'
            f'{petals}<circle r="6" fill="#FFE08A"/></g>')


def scene(W, H, gy, duo_x, duo_k, sun, clouds, seed):
    rnd = random.Random(seed)
    U = round(34 * duo_k)   # whole pixels, so no hairline seams
    bx = duo_x
    cx = duo_x + 15.4 * U      # Clawd's stretched arm reaches the bunny's side
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#C9B8E8"/><stop offset=".45" stop-color="#F3C6CF"/>
    <stop offset=".8" stop-color="#FBE2CF"/><stop offset="1" stop-color="#FDF0E2"/>
  </linearGradient>
  <radialGradient id="glow"><stop offset="0" stop-color="#FFF3D6" stop-opacity=".95"/>
    <stop offset=".55" stop-color="#FFE6C4" stop-opacity=".5"/><stop offset="1" stop-color="#FFE6C4" stop-opacity="0"/></radialGradient>
  <filter id="px" x="-5%" y="-5%" width="110%" height="110%">
    <feMorphology in="SourceAlpha" operator="dilate" radius="{max(3, round(U * .14))}" result="d"/>
    <feFlood flood-color="#7A5A4C"/><feComposite in2="d" operator="in"/>
    <feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>
<circle cx="{sun[0]}" cy="{sun[1]}" r="{sun[2] * 2.2}" fill="url(#glow)"/>
<circle cx="{sun[0]}" cy="{sun[1]}" r="{sun[2]}" fill="#FFF1D2"/>''']
    for _ in range(int(W * H / 52000)):
        sx, sy = rnd.uniform(0, W), rnd.uniform(0, gy * 0.6)
        parts.append(sparkle(sx, sy, rnd.uniform(5, 14), op=rnd.uniform(.4, .95)))
    for c in clouds:
        parts.append(cloud(*c))
    # hills
    parts.append(f'<path d="M0,{gy - 120} C{W*.25},{gy - 230} {W*.55},{gy - 60} {W},{gy - 170} L{W},{H} L0,{H} Z" fill="#CFE2BE"/>')
    parts.append(f'<path d="M0,{gy + 40} C{W*.3},{gy - 40} {W*.6},{gy - 20} {W},{gy + 60} L{W},{H} L0,{H} Z" fill="#B5D3A0"/>')
    for _ in range(int(W / 55)):
        fx = rnd.uniform(0, W); fy = rnd.uniform(gy + 90, H - 20)
        parts.append(flower(fx, fy, rnd.uniform(.7, 1.3) * duo_k, rnd.choice(["#FFFFFF", "#F8C8D4", "#FBD9A8", "#D8CCF2"])))
    # the duo, standing on the front hill
    fy = round(gy + 50 * duo_k)
    for sx, rx in ((bx + 8.5 * U, 7.6 * U), (cx + 6 * U, 6.4 * U)):
        parts.append(f'<ellipse cx="{sx}" cy="{fy + 8}" rx="{rx}" ry="{0.55 * U}" fill="#5b4a3a" opacity=".16"/>')
    parts.append(f'<g filter="url(#px)">{bunny(bx, fy, U)}</g>')
    parts.append(f'<g filter="url(#px)">{clawd(round(cx), fy, U)}</g>')
    # floating hearts between them
    hx, hy = duo_x + 16 * U, gy - 420 * duo_k
    parts.append(heart(hx, hy, 1.5 * duo_k))
    parts.append(heart(hx + 95 * duo_k, hy - 95 * duo_k, .9 * duo_k, op=.75))
    parts.append(heart(hx - 40 * duo_k, hy - 160 * duo_k, .6 * duo_k, op=.55))
    parts.append(sparkle(hx + 170 * duo_k, hy + 20 * duo_k, 22 * duo_k, c="#FFFFFF"))
    parts.append(sparkle(hx - 120 * duo_k, hy - 40 * duo_k, 16 * duo_k, c="#FFFFFF"))
    parts.append("</svg>")
    return "\n".join(parts)


VARIANTS = {
    "desktop": dict(W=2560, H=1440, gy=1150, duo_x=1120, duo_k=1.0, sun=(2050, 430, 150),
                    clouds=[(520, 330, 1.2), (1180, 210, .8), (2300, 640, .9)], seed=7),
    "phone": dict(W=1290, H=2796, gy=2150, duo_x=120, duo_k=1.05, sun=(900, 900, 140),
                  clouds=[(260, 700, 1.0), (1050, 1350, .8), (330, 1600, .6)], seed=11),
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else HERE
    jobs = []
    for name, v in VARIANTS.items():
        svg_path = os.path.join(out, f"bunny_clawd_{name}.svg")
        open(svg_path, "w").write(scene(**v))
        jobs += [svg_path, os.path.join(out, f"bunny_clawd_{name}.png"), str(v["W"]), str(v["H"])]
    subprocess.run(["node", os.path.join(HERE, "render.js"), *jobs], check=True)

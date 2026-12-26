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
    s = [f'<ellipse cx="{x + 6 * U}" cy="{feet_y + 6}" rx="{6.2 * U}" ry="{0.55 * U}" fill="#5b4a3a" opacity=".16"/>']
    for lu in (2, 4, 7, 9):
        s.append(R(lu, 6, lu + 1, 8, ORANGE))
    s.append(R(1, 0, 11, 6, ORANGE))
    s.append(R(1, 5.6, 11, 6, ORANGE_D))
    s.append(R(0, 3, 1, 4, ORANGE))
    # left arm stretched out sideways to touch the bunny's floppy ear
    s.append(R(-1.3, 3, 1, 4, ORANGE))
    s.append(R(11, 3, 12, 4, ORANGE))
    # eyes, with happy blush
    for eu in (3, 8):
        s.append(R(eu, 1, eu + 1, 3, EYE))
    for bu in (1.8, 8.9):
        s.append(R(bu, 3.3, bu + 1.3, 3.9, "#F2A08E", 'opacity=".85"'))
    return "\n".join(s)


def bunny(x, y, k=1.0):
    """Soft lop-eared bunny sitting; (x, y) = bottom centre. Faces right toward Clawd."""
    return f'''
<g transform="translate({x},{y}) scale({k})" stroke="{LINE}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
  <ellipse cx="0" cy="8" rx="175" ry="22" fill="#5b4a3a" opacity=".16" stroke="none"/>
  <circle cx="-150" cy="-70" r="40" fill="#FFFDF9"/>
  <path d="M-150,-10 C-175,-140 -95,-235 0,-235 C95,-235 170,-150 150,-10 Z" fill="#FFF8EF"/>
  <ellipse cx="-78" cy="-14" rx="66" ry="28" fill="#FFF8EF"/>
  <ellipse cx="82" cy="-14" rx="66" ry="28" fill="#FFF8EF"/>
  <path d="M-108,-16 l0,-12 M-92,-14 l0,-12" stroke-width="5" opacity=".55"/>
  <path d="M112,-16 l0,-12 M96,-14 l0,-12" stroke-width="5" opacity=".55"/>
  <!-- carrot held in paws -->
  <g transform="translate(14,-112) rotate(-22) scale(.8)">
    <path d="M-10,-70 C10,-90 30,-90 38,-74 M0,-72 C0,-104 18,-112 26,-108 M-8,-70 C-28,-98 -14,-112 -2,-106"
          fill="none" stroke="#5E9B5A" stroke-width="10"/>
    <path d="M-26,-64 C-10,-78 22,-78 32,-62 L6,64 C2,72 -6,72 -8,62 Z" fill="#F29A4A"/>
    <path d="M-14,-30 l16,4 M-6,6 l14,3 M-2,36 l10,2" stroke-width="5" opacity=".6"/>
  </g>
  <ellipse cx="-28" cy="-120" rx="34" ry="28" fill="#FFF8EF"/>
  <ellipse cx="56" cy="-112" rx="34" ry="28" fill="#FFF8EF"/>
  <!-- head, tilted toward Clawd -->
  <g transform="translate(10,-330) rotate(9)">
    <ellipse cx="0" cy="0" rx="172" ry="142" fill="#FFF8EF"/>
    <!-- lop ears -->
    <path d="M-110,-95 C-205,-110 -245,-20 -222,90 C-212,150 -150,160 -142,110 C-135,50 -130,-20 -80,-90 Z" fill="#E9C9A6"/>
    <path d="M-120,-60 C-182,-55 -205,20 -192,88 C-186,118 -162,118 -160,92 C-156,40 -150,-10 -112,-55 Z" fill="#F7C3BC" stroke="none"/>
    <path d="M110,-95 C205,-110 245,-20 222,90 C212,150 150,160 142,110 C135,50 130,-20 80,-90 Z" fill="#E9C9A6"/>
    <path d="M120,-60 C182,-55 205,20 192,88 C186,118 162,118 160,92 C156,40 150,-10 112,-55 Z" fill="#F7C3BC" stroke="none"/>
    <path d="M-70,-128 C-30,-150 30,-150 70,-128" fill="none" stroke="#E9C9A6" stroke-width="22"/>
    <!-- face -->
    <ellipse cx="-62" cy="8" rx="20" ry="26" fill="#3B2E2A" stroke="none"/>
    <ellipse cx="62" cy="8" rx="20" ry="26" fill="#3B2E2A" stroke="none"/>
    <circle cx="-55" cy="-2" r="8" fill="#fff" stroke="none"/>
    <circle cx="69" cy="-2" r="8" fill="#fff" stroke="none"/>
    <circle cx="-68" cy="18" r="3.5" fill="#fff" stroke="none"/>
    <circle cx="56" cy="18" r="3.5" fill="#fff" stroke="none"/>
    <ellipse cx="-104" cy="52" rx="30" ry="16" fill="#F6A6A6" opacity=".6" stroke="none"/>
    <ellipse cx="104" cy="52" rx="30" ry="16" fill="#F6A6A6" opacity=".6" stroke="none"/>
    <path d="M-11,36 Q0,30 11,36 Q4,48 0,48 Q-4,48 -11,36 Z" fill="#F08A93" stroke-width="4"/>
    <path d="M0,48 l0,8 M-20,58 Q-10,70 0,58 Q10,70 20,58" fill="none" stroke-width="5"/>
  </g>
</g>'''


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
    U = 34 * duo_k
    bx = duo_x
    cx = duo_x + 245 * duo_k
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#C9B8E8"/><stop offset=".45" stop-color="#F3C6CF"/>
    <stop offset=".8" stop-color="#FBE2CF"/><stop offset="1" stop-color="#FDF0E2"/>
  </linearGradient>
  <radialGradient id="glow"><stop offset="0" stop-color="#FFF3D6" stop-opacity=".95"/>
    <stop offset=".55" stop-color="#FFE6C4" stop-opacity=".5"/><stop offset="1" stop-color="#FFE6C4" stop-opacity="0"/></radialGradient>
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
    parts.append(bunny(bx, gy + 50 * duo_k, 0.95 * duo_k))
    parts.append(clawd(cx, gy + 50 * duo_k, U))
    # floating hearts between them
    hx, hy = duo_x + 230 * duo_k, gy - 470 * duo_k
    parts.append(heart(hx, hy, 1.5 * duo_k))
    parts.append(heart(hx + 95 * duo_k, hy - 95 * duo_k, .9 * duo_k, op=.75))
    parts.append(heart(hx - 40 * duo_k, hy - 160 * duo_k, .6 * duo_k, op=.55))
    parts.append(sparkle(hx + 170 * duo_k, hy + 20 * duo_k, 22 * duo_k, c="#FFFFFF"))
    parts.append(sparkle(hx - 120 * duo_k, hy - 40 * duo_k, 16 * duo_k, c="#FFFFFF"))
    parts.append("</svg>")
    return "\n".join(parts)


VARIANTS = {
    "desktop": dict(W=2560, H=1440, gy=1150, duo_x=1450, duo_k=1.0, sun=(2050, 430, 150),
                    clouds=[(520, 330, 1.2), (1180, 210, .8), (2300, 640, .9)], seed=7),
    "phone": dict(W=1290, H=2796, gy=2150, duo_x=410, duo_k=1.05, sun=(900, 900, 140),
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

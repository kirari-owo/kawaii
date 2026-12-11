"""Close-up 'photo' of Clawd pressed right up to the lens: only the top of the head and the eyes show."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1440
SS = 2
rng = np.random.default_rng(7)

def S(v): return int(round(v * SS))

# ---------- background: dim warm room, out of focus ----------
bg = Image.new("RGB", (W * SS, H * SS))
y = np.linspace(0, 1, H * SS)[:, None]
top, bot = np.array([46, 40, 38]), np.array([120, 98, 82])
grad = (top + (bot - top) * y ** 1.3)[:, None, :].repeat(W * SS, 1).reshape(H * SS, W * SS, 3)
bg = Image.fromarray(grad.astype(np.uint8))
d = ImageDraw.Draw(bg, "RGBA")
# window light + lamp glow + a shelf, all to be blurred away
d.rectangle([S(640), S(120), S(1000), S(560)], fill=(214, 222, 228, 150))
d.ellipse([S(60), S(260), S(360), S(560)], fill=(255, 190, 120, 120))
d.rectangle([S(0), S(600), S(W), S(640)], fill=(70, 56, 48, 200))
for _ in range(14):  # bokeh dots
    cx, cy, r = rng.uniform(0, W), rng.uniform(80, 640), rng.uniform(18, 46)
    d.ellipse([S(cx - r), S(cy - r), S(cx + r), S(cy + r)],
              fill=(255, int(rng.uniform(190, 235)), int(rng.uniform(130, 190)), int(rng.uniform(40, 90))))
bg = bg.filter(ImageFilter.GaussianBlur(S(38)))

# ---------- Clawd, huge, filling the bottom of the frame ----------
ORANGE = np.array([217, 119, 87])
cl = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
cd = ImageDraw.Draw(cl)
head_top = 600
cd.rectangle([S(-80), S(head_top), S(W + 80), S(H + 40)], fill=tuple(ORANGE) + (255,))
# eyes: enormous pixel eyes, bottom cropped by the frame edge
eye_w, eye_top = 200, 930
for ex in (200, 680):
    cd.rectangle([S(ex), S(eye_top), S(ex + eye_w), S(eye_top + 600)], fill=(26, 20, 17, 255))
    # glossy reflection of the window, square-ish to stay pixel-y
    cd.rectangle([S(ex + 30), S(eye_top + 32), S(ex + 74), S(eye_top + 82)], fill=(250, 246, 240, 235))
    cd.rectangle([S(ex + 88), S(eye_top + 40), S(ex + 108), S(eye_top + 60)], fill=(250, 246, 240, 150))
# shading: light from the top-left window, darker toward the bottom
a = np.array(cl).astype(np.float32)
yy = np.linspace(0, 1, H * SS)[:, None]
xx = np.linspace(0, 1, W * SS)[None, :]
shade = 1.10 - 0.38 * np.clip((yy - head_top / H) / (1 - head_top / H), 0, 1) - 0.10 * xx
rim = np.exp(-((yy * H - head_top) / 10) ** 2) * 0.18  # bright rim catching light on the top edge
body = (a[..., 3] > 0) & (a[..., 0] > 100)
for c in range(3):
    a[..., c] = np.where(body, a[..., c] * shade + 255 * rim, a[..., c])
# fine surface texture (soft plush / matte plastic)
tex = rng.normal(0, 5, (H * SS, W * SS))
for c in range(3):
    a[..., c] = np.where(body, a[..., c] + tex, a[..., c])
cl = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
# too close to the lens: the top edge is soft, the eyes are in focus
far = cl.filter(ImageFilter.GaussianBlur(S(7)))
near = cl.filter(ImageFilter.GaussianBlur(S(1.2)))
m = Image.fromarray((np.clip((yy * H - head_top - 40) / 220, 0, 1) * 255).astype(np.uint8).repeat(W * SS, 1))
cl = Image.composite(near, far, m).rotate(-2.2, resample=Image.BICUBIC, center=(W * SS / 2, H * SS))
img = Image.alpha_composite(bg.convert("RGBA"), cl).convert("RGB")

# ---------- lens: mild barrel distortion ----------
arr = np.array(img).astype(np.float32)
h, w = arr.shape[:2]
gy, gx = np.mgrid[0:h, 0:w].astype(np.float32)
nx, ny = (gx - w / 2) / (w / 2), (gy - h / 2) / (h / 2)
r2 = nx ** 2 + ny ** 2
k = 0.06
sx = np.clip((nx * (1 - k * r2)) * w / 2 + w / 2, 0, w - 1).astype(np.int32)
sy = np.clip((ny * (1 - k * r2)) * h / 2 + h / 2, 0, h - 1).astype(np.int32)
arr = arr[sy, sx]
img = Image.fromarray(arr.astype(np.uint8)).resize((W, H), Image.LANCZOS)

# ---------- photo finish: chromatic aberration, grade, vignette, grain ----------
arr = np.array(img).astype(np.float32)
arr[..., 0] = np.roll(arr[..., 0], 2, axis=1)
arr[..., 2] = np.roll(arr[..., 2], -2, axis=1)
arr = arr * np.array([1.04, 1.0, 0.93]) + np.array([6, 2, 0])  # warm grade
gy, gx = np.mgrid[0:H, 0:W].astype(np.float32)
v = ((gx - W / 2) / (W * 0.72)) ** 2 + ((gy - H / 2) / (H * 0.72)) ** 2
arr *= (1 - 0.45 * np.clip(v, 0, 1) ** 1.4)[..., None]
arr += rng.normal(0, 7, (H, W, 1))
arr = np.clip(arr, 0, 255)
Image.fromarray(arr.astype(np.uint8)).save("clawd_peek_photo.png")
print("saved clawd_peek_photo.png")

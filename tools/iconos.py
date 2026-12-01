"""Genera los iconos de la app y la imagen para compartir (python tools/iconos.py)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
S = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
OUT = os.path.join(os.path.dirname(__file__), '..', 'icons')

def fondo(w, h):
    img = Image.new('RGB', (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):  # degradado de tapete
        t = y / h
        d.line([(0, y), (w, y)], fill=(int(4 + 9 * (1 - t)), int(48 + 80 * (1 - t)), int(29 + 45 * (1 - t))))
    # rayas diagonales suaves
    over = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(over)
    step = max(w, h) // 12
    for x in range(-h, w + h, step):
        od.line([(x, h), (x + h, 0)], fill=(255, 255, 255, 14), width=step // 3)
    img.paste(over, (0, 0), over)
    return img

def carta(size, rango, palo, color):
    w, h = size, int(size * 1.4)
    c = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0))
    sh = Image.new('RGBA', c.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 26, 20 + w, 26 + h], radius=w // 9, fill=(0, 0, 0, 110))
    c = Image.alpha_composite(c, sh.filter(ImageFilter.GaussianBlur(w // 25)))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([20, 20, 20 + w, 20 + h], radius=w // 9, fill=(255, 255, 255, 255), outline=(210, 220, 214, 255), width=max(2, w // 60))
    f = ImageFont.truetype(B, int(w * 0.42))
    d.text((20 + w * 0.12, 20 + h * 0.05), rango, font=f, fill=color)
    fp = ImageFont.truetype(S, int(w * 0.62))
    d.text((20 + w / 2, 20 + h * 0.64), palo, font=fp, fill=color, anchor='mm')
    return c

def mano(size):
    """Dos cartas abiertas en abanico (A♠ y K♥), en un lienzo cuadrado transparente."""
    lienzo = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    cw = int(size * 0.42)
    k = carta(cw, 'K', '♥', (217, 45, 58, 255)).rotate(-12, expand=True, resample=Image.BICUBIC)
    a = carta(cw, 'A', '♠', (17, 24, 39, 255)).rotate(12, expand=True, resample=Image.BICUBIC)
    lienzo.alpha_composite(k, (int(size * 0.5 - k.width * 0.18), int(size / 2 - k.height / 2 + size * 0.02)))
    lienzo.alpha_composite(a, (int(size * 0.5 - a.width * 0.82), int(size / 2 - a.height / 2 - size * 0.02)))
    return lienzo

def icono(n, escala=1.0, nombre=None):
    img = fondo(n, n).convert('RGBA')
    m = mano(int(n * escala))
    img.alpha_composite(m, ((n - m.width) // 2, (n - m.height) // 2))
    img.convert('RGB').save(os.path.join(OUT, nombre), optimize=True)

icono(512, 1.0, 'icono-512.png')
icono(192, 1.0, 'icono-192.png')
icono(180, 1.0, 'icono-apple-180.png')
icono(512, 0.78, 'icono-maskable-512.png')

# imagen para compartir 1200x630
W, H = 1200, 630
img = fondo(W, H).convert('RGBA')
m = mano(520)
img.alpha_composite(m, (W - 560, (H - 520) // 2))
d = ImageDraw.Draw(img)
d.rectangle([0, H - 14, W, H], fill=(255, 197, 49))
fb = ImageFont.truetype(B, 92)
d.text((70, 150), 'PIZARRA', font=fb, fill='white')
d.text((70, 250), 'DE PÓKER', font=fb, fill='white')
fs = ImageFont.truetype(S, 34)
d.text((72, 380), "Equity · Pot odds · Outs · Rangos", font=fs, fill=(220, 240, 228))
d.text((72, 428), "Texas Hold'em y Omaha PLO5", font=fs, fill=(220, 240, 228))
fa = ImageFont.truetype(B, 26)
d.rounded_rectangle([70, 500, 560, 548], radius=10, fill=(255, 197, 49))
d.text((88, 510), 'Herramienta de estudio · +18', font=fa, fill=(29, 22, 0))
img.convert('RGB').save(os.path.join(OUT, '..', 'compartir.png'), optimize=True)
print('ok')

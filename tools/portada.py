#!/usr/bin/env python3
"""Genera la portada de un artículo del blog de Mark Travels (1200x630, JPG).

Uso:  python3 tools/portada.py <slug> "<Categoría>" "<Título>" [variante 0-3]
Deja: img/blog/<slug>.jpg

Estilo fijo de la marca: fondo oscuro, sol rojo, cordillera verde y carretera con línea
blanca (los elementos del logo), título en Archivo. La variante cambia el encuadre.
Necesita Playwright (pip install playwright). Si el Chromium de Playwright no está
instalado, usa el navegador indicado en la variable CHROME (ruta al ejecutable).
"""
import html
import os
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
E = html.escape

VARIANTES = [
    {'sol': (870, 300, 120), 'vx': 870},
    {'sol': (980, 270, 95), 'vx': 980},
    {'sol': (800, 320, 140), 'vx': 820},
    {'sol': (1040, 290, 110), 'vx': 1000},
]


def documento(cat, titulo, v):
    sx, sy, sr = v['sol']
    vx = v['vx']
    tam = 64 if len(titulo) < 55 else 54 if len(titulo) < 80 else 46
    fuentes = ''.join(
        f'@font-face{{font-family:"Archivo";font-weight:{w};src:url(file://{RAIZ}/assets/fonts/archivo-latin-{w}-normal.woff2) format("woff2")}}'
        for w in (700, 900))
    fuentes += f'@font-face{{font-family:"Figtree";font-weight:600;src:url(file://{RAIZ}/assets/fonts/figtree-latin-600-normal.woff2) format("woff2")}}'
    logo = f'file://{RAIZ}/img/logo-dark-192.png'
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{fuentes}
*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;overflow:hidden;position:relative;background:#0c0d0e;font-family:"Figtree",sans-serif}}
svg{{position:absolute;inset:0}}
.sh{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(12,13,14,.97) 0%,rgba(12,13,14,.86) 42%,rgba(12,13,14,.1) 75%)}}
.tx{{position:absolute;left:64px;top:64px;bottom:64px;width:640px;display:flex;flex-direction:column;justify-content:center}}
.k{{align-self:flex-start;font-family:"Archivo";font-weight:700;font-size:20px;letter-spacing:.14em;text-transform:uppercase;color:#fff;background:#e3141f;padding:8px 18px;border-radius:999px;margin-bottom:26px}}
h1{{font-family:"Archivo";font-weight:900;font-size:{tam}px;line-height:1.06;letter-spacing:-.025em;word-spacing:.06em;color:#f7f6f2}}
.lg{{position:absolute;left:64px;bottom:44px;height:58px}}
</style></head><body>
<svg viewBox="0 0 1200 630" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1119"/><stop offset=".75" stop-color="#1c1014"/></linearGradient>
<radialGradient id="h"><stop offset="0" stop-color="#e3141f" stop-opacity=".5"/><stop offset="1" stop-color="#e3141f" stop-opacity="0"/></radialGradient></defs>
<rect width="1200" height="630" fill="url(#c)"/>
<circle cx="{sx}" cy="{sy}" r="{sr*2.2}" fill="url(#h)"/><circle cx="{sx}" cy="{sy}" r="{sr}" fill="#e3141f"/>
<path d="M300 420 L420 330 L500 380 L610 270 L700 350 L800 250 L900 340 L1000 260 L1100 330 L1200 290 V630 H300Z" fill="#123d27"/>
<path d="M782 266 L800 250 L818 265 L808 263 L800 270 L791 264Z M985 273 L1000 260 L1015 272 L1007 270 L1000 276 L992 271Z" fill="#cfd6d2" opacity=".85"/>
<path d="M300 470 L460 400 L600 440 L760 380 L900 430 L1040 385 L1200 420 V630 H300Z" fill="#0d2f1d"/>
<path d="M300 560 C 600 470, 800 430, 1200 450 V630 H300Z" fill="#0b100d"/>
<path d="M{vx-4} 412 C {vx-40} 470, {vx-170} 540, {vx-280} 630 L{vx+300} 630 C {vx+150} 530, {vx+40} 470, {vx+4} 412Z" fill="#17191b"/>
<path d="M{vx} 414 C {vx-2} 470, {vx-20} 540, {vx+10} 630" fill="none" stroke="#f4f2ee" stroke-width="7" stroke-dasharray="34 40"/>
</svg>
<div class="sh"></div>
<div class="tx"><span class="k">{E(cat)}</span><h1>{E(titulo)}</h1></div>
<img class="lg" src="{logo}" alt="">
</body></html>'''


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    slug, cat, titulo = sys.argv[1:4]
    v = VARIANTES[int(sys.argv[4]) % len(VARIANTES)] if len(sys.argv) > 4 else VARIANTES[len(slug) % len(VARIANTES)]
    salida = os.path.join(RAIZ, 'img', 'blog', slug + '.jpg')
    os.makedirs(os.path.dirname(salida), exist_ok=True)
    tmp = os.path.join(RAIZ, '.portada-tmp.html')
    open(tmp, 'w', encoding='utf-8').write(documento(cat, titulo, v))
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        try:
            b = p.chromium.launch()
        except Exception:
            b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'),
                                  args=['--no-sandbox', '--single-process', '--no-zygote'])
        pg = b.new_page(viewport={'width': 1200, 'height': 630})
        pg.goto('file://' + tmp)
        pg.wait_for_load_state('networkidle')
        pg.evaluate('document.fonts.ready')
        pg.wait_for_timeout(200)
        pg.screenshot(path=salida, type='jpeg', quality=86)
        b.close()
    os.unlink(tmp)
    print('Portada lista:', os.path.relpath(salida, RAIZ))


if __name__ == '__main__':
    main()

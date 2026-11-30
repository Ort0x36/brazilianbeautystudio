"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
import re
MARCA = re.search(r"MARCA = '(.*?)'\n", (HERE / "build.py").read_text()).group(1)
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Hind:wght@500;600;700&family=Rozha+One&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#F3ECE1;font-family:Hind,sans-serif;color:#1B1716;position:relative}}
.ondas{{position:absolute;inset:0}}
.txt{{position:absolute;left:64px;top:64px;width:560px}}
.m{{display:flex;align-items:center;gap:18px}} .m svg{{width:96px;height:96px}}
h1{{font-family:'Rozha One',serif;font-weight:400;font-size:86px;line-height:.98;margin-top:26px}}
.s{{font-size:22px;letter-spacing:.14em;font-weight:600;color:#6B5F57;margin-top:6px}}
.f{{font-size:34px;line-height:1.2;margin-top:26px;font-weight:500}} .f b{{color:#8E4424;font-weight:700}}
.selos{{display:flex;gap:12px;margin-top:30px}} .selos span{{background:#1B1716;color:#F3ECE1;border-radius:999px;padding:12px 20px 9px;font-size:23px;font-weight:600}} .selos span b{{color:#F0DDBF}}
.fotos{{position:absolute;right:40px;top:40px;width:500px;height:550px}}
.fotos div{{position:absolute;overflow:hidden;clip-path:path('M0 0Z');background:#E8DCC8}}
.fotos img{{width:100%;height:100%;object-fit:cover}}
.a{{left:120px;top:0;width:320px;height:470px;border-radius:160px 160px 26px 26px}}
.b{{left:0;top:250px;width:190px;height:280px;border-radius:95px 95px 20px 20px;border:6px solid #F3ECE1}}
.c{{left:330px;top:300px;width:170px;height:250px;border-radius:85px 85px 20px 20px;border:6px solid #F3ECE1}}
.fotos div{{clip-path:none}}
</style></head><body>
<svg class="ondas" width="1200" height="630"><defs><pattern id="p" width="64" height="120" patternUnits="userSpaceOnUse"><path d="M16 0C30 20 2 40 16 60S30 100 16 120M48 0C62 20 34 40 48 60S62 100 48 120" fill="none" stroke="#D9CBB4" stroke-width="1.4"/></pattern></defs><rect width="1200" height="630" fill="url(#p)"/></svg>
<div class="txt"><div class="m">{MARCA}</div>
<h1>Brazilian Beauty</h1><p class="s">STUDIO · 61 BOLTON ST · DUBLIN 1</p>
<p class="f">Cris &amp; Bruna: <b>morena iluminada</b>, balayage, curls and keratin</p>
<div class="selos"><span><b>5.0</b> Treatwell · 486 reviews</span><span><b>4.9</b> Google</span></div></div>
<div class="fotos"><div class="a"><img src="{IMG}/mel-1.jpg" style="object-position:50% 20%"></div><div class="b"><img src="{IMG}/morena-3.jpg"></div><div class="c"><img src="{IMG}/cachos-4.jpg"></div></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")

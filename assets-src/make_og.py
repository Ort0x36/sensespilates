"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Logo grande, frase do que é, foto real do estúdio no formato dos espelhos e dois selos verdadeiros."""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; SITE = HERE.parent
sys.path.insert(0, str(HERE))
from logo import logo  # noqa: E402
IMG = (SITE / "img").as_uri(); FON = (SITE / "fonts").as_uri()
SEIXO = "M.52 0C.74 0 .86.08.9.2c.05.15-.02.24.03.38.06.16.08.27.02.38C.88.99.7 1 .5 1 .3 1 .12.98.06.86.01.75.06.63.05.5.04.36-.02.24.04.14.1.04.3 0 .52 0z"
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<style>
@font-face{{font-family:LS;src:url({FON}/league-spartan.woff2);font-weight:300 600}}
@font-face{{font-family:GA;src:url({FON}/gantari.woff2);font-weight:400 700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#84847A;color:#F2EFE6;font-family:GA;position:relative}}
.esq{{position:absolute;left:70px;top:70px;width:560px}}
.esq svg{{width:470px;height:auto;display:block}}
h1{{font:300 46px/1.12 LS;margin-top:40px;color:#F2EFE6}}
h1 b{{font-weight:500;color:#FFFFFF}}
.selos{{display:flex;gap:14px;margin-top:34px}}
.selos span{{background:#4A4B42;border-radius:999px;padding:12px 22px;font:600 24px/1 GA}}
.selos span i{{font-style:normal;color:#E9B95C}}
.foto{{position:absolute;right:56px;top:40px;width:460px;height:550px}}
.foto .v{{position:absolute;inset:0;clip-path:url(#s)}}
.foto img{{width:100%;height:100%;object-fit:cover;object-position:38% 60%}}
.foto svg.l{{position:absolute;inset:-12px;width:484px;height:574px;overflow:visible}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs><clipPath id="s" clipPathUnits="objectBoundingBox"><path d="{SEIXO}"/></clipPath></defs></svg>
<div class="esq">{logo("#F2EFE6")}
<h1>Pilates e fisioterapia no <b>Jardim Guapituba, Mauá</b></h1>
<div class="selos"><span><i>5,0</i> no Google</span><span>Aula avaliativa</span></div></div>
<div class="foto"><svg class="l" viewBox="0 0 1 1" preserveAspectRatio="none"><path d="{SEIXO}" fill="none" stroke="#E9B95C" stroke-width="5" vector-effect="non-scaling-stroke"/></svg>
<div class="v"><img src="{IMG}/estudio-aparelhos-1400.jpg"></div></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
    pg.screenshot(path=str(SITE / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (SITE / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")

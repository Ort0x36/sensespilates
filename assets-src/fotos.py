"""Prepara as fotos do site (rodar uma vez): python3 assets-src/fotos.py
Origem (todas públicas, só para a prévia):
 - estudio-aparelhos: foto da ficha do Google Maps (perfil do estúdio), 1600 px
 - recepcao: post do Instagram de 06/02/2026 (DUa8vKLAO5P)
 - estudio-longo, tati: quadros do reel de 11/10/2026 (DeXHBp9zg3s, 28,5 s e 18 s), sem texto por cima
 - barrel: quadro do reel de 15/11/2026 (Dfx7esDgj_a), recorte abaixo da legenda
 - outubro-rosa: post de 20/10/2026 (DeuvDHWAaTB), evento Audi & Pilates (só adultos)
Sem fotos com crianças."""
import pathlib
from PIL import Image, ImageOps
H = pathlib.Path(__file__).resolve().parent; SITE = H.parent; D = SITE.parent / "docs"; OUT = SITE / "img"
def salvar(im, nome, larguras):
    im = im.convert("RGB")
    for w in larguras:
        x = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        x.save(OUT / f"{nome}-{w}.jpg", quality=82, optimize=True, progressive=True)
        print(nome, w, x.size)
salvar(Image.open(D / "maps2/foto0.jpg"), "estudio-aparelhos", [800, 1400])
salvar(Image.open(D / "ig/02-hd.jpg"), "recepcao", [700, 1059])
im = Image.open(D / "ig2/hq/t-28.5.jpg"); salvar(im.crop((110, 120, 720, 1180)), "estudio-longo", [610])
im = Image.open(D / "ig2/hq/t-18.jpg"); salvar(im.crop((0, 300, 720, 1260)), "tati", [600])
av = im.crop((130, 330, 610, 810)); salvar(av, "tati-rosto", [80, 160])
im = Image.open(D / "ig2/hq/d-34.5.jpg"); salvar(im.crop((0, 770, 720, 1280)), "barrel", [720])
salvar(Image.open(D / "ig/08-hd.jpg"), "outubro-rosa", [700])
# recortes da foto do Google para o carrossel (um aparelho por cartão)
im = Image.open(D / "maps2/foto0.jpg")
salvar(im.crop((150, 380, 1050, 901)), "reformer", [800])
salvar(im.crop((640, 40, 1300, 620)), "cadillac", [700])

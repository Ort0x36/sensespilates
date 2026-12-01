"""Logo do Senses redesenhado em vetor, fiel ao original do Instagram (docs/ig/logo.jpg):
"senses" em minúsculas, geométrico e fino, letras quase encostadas; embaixo "PILATES E FISIOTERAPIA"
em caixa alta fina e espaçada, recuado à direita. As letras são curvas (não dependem de fonte instalada).
As formas vêm da Poppins ExtraLight/Light (OFL), a mais parecida com o desenho do logo."""
import pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
H = pathlib.Path(__file__).resolve().parent / "fontes-logo"
SALVIA, CREME, SALVIA_ESC = "#84847A", "#F2EFE6", "#6E6F62"

def _r(d):
    import re
    return re.sub(r"-?\d+\.\d+", lambda m: f"{float(m.group()):.1f}".rstrip("0").rstrip("."), d)

def texto(fonte, s, x, y, tam, track=0.0):
    """curvas do texto s com a linha de base em y; track em fração do tamanho. Devolve (d, largura)."""
    f = TTFont(H / fonte); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    esc = tam / upm; pen = SVGPathPen(gs); cx = x
    for ch in s:
        g = cmap[ord(ch)]
        tp = TransformPen(pen, (esc, 0, 0, -esc, cx, y)); gs[g].draw(tp)
        cx += gs[g].width * esc + track * tam
    return _r(pen.getCommands()), cx - x - track * tam

# palavra e subtítulo, numa caixa de 600 x 200 (proporção do logo original)
D_SENSES, W_SENSES = texto("Poppins-100.ttf", "senses", 0, 120, 160, -0.03)
D_SENSES_P, _ = texto("Poppins-200.ttf", "senses", 0, 120, 160, -0.03)   # versão para tamanhos pequenos
D_SUB, W_SUB = texto("Poppins-300.ttf", "PILATES E FISIOTERAPIA", 0, 0, 25, 0.30)
SUB_X = W_SENSES - W_SUB - 6
D_SUB, _ = texto("Poppins-300.ttf", "PILATES E FISIOTERAPIA", SUB_X, 174, 25, 0.30)
VB = f"-6 18 {W_SENSES + 12:.0f} 166"

def logo(cor=CREME, sub=None, classe="", pequena=False, rotulo=True):
    """pequena=True: traço um pouco mais grosso, para topo e rodapé (abaixo de uns 60 px de altura)"""
    sub = sub or cor
    c = f' class="{classe}"' if classe else ""
    a = ' role="img" aria-label="Senses Pilates e Fisioterapia"' if rotulo else ' aria-hidden="true"'
    return (f'<svg{c} viewBox="{VB}"{a}>'
            f'<path style="fill:{cor}" d="{D_SENSES_P if pequena else D_SENSES}"/><path style="fill:{sub}" d="{D_SUB}"/></svg>')

def palavra(cor=CREME, pequena=True):
    return f'<svg viewBox="-4 18 {W_SENSES + 8:.0f} 110" aria-hidden="true"><path style="fill:{cor}" d="{D_SENSES_P if pequena else D_SENSES}"/></svg>'

def selo(fundo=SALVIA, cor=CREME, r=100):
    """selo redondo (foto de perfil, favicon, botão de WhatsApp sem rosto): logo dentro do círculo sálvia"""
    s = 146 / (W_SENSES + 12)
    return (f'<svg viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="{r}" style="fill:{fundo}"/>'
            f'<g transform="translate({100 - (W_SENSES/2) * s:.1f} {100 - 100*s:.1f}) scale({s:.4f})"><path style="fill:{cor}" d="{D_SENSES}"/><path style="fill:{cor}" d="{D_SUB}"/></g></svg>')

if __name__ == "__main__":
    out = pathlib.Path(__file__).resolve().parent.parent / "logo.svg"
    out.write_text(logo(CREME).replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1), encoding="utf-8")
    print("W", W_SENSES, "sub", W_SUB, "len", len(D_SENSES) + len(D_SUB))

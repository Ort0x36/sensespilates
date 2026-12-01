# Site (prévia): Senses Pilates e Fisioterapia, Mauá

- **Gerar:** dentro de `site/`, `python3 assets-src/build.py` (index.html, favicon, robots, sitemap) e `python3 assets-src/make_og.py` (og-image.jpg).
- **Fotos:** `python3 assets-src/fotos.py` refaz os recortes a partir de `../docs/` (origem de cada foto no topo do arquivo). Sem fotos com crianças.
- **Logo:** `assets-src/logo.py` (vetor fiel, em curvas; fontes de referência em `assets-src/fontes-logo/`, licença OFL).
- **WhatsApp:** `WHATSAPP_NUMBER` no fim do `assets-src/index.src.html`. Na prévia fica vazio; o número público do estúdio é 5511992997502 (Google e posts do Instagram). Para ligar, preencha e tire os dois avisos `data-previa`.
- **Horário:** objeto `HOR` no fim do `index.src.html`. Só a terça é pública (Google, 01/12/2026); os outros dias mostram "confirme pelo WhatsApp" até o estúdio passar a semana.
- **Prévia:** `PREVIEW = True` no build.py (noindex). Fontes League Spartan e Gantari servidas do próprio site (`fonts/`).

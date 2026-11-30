# Site: Brazilian Beauty Studio (prévia)

- Para gerar: `python3 assets-src/build.py` (dentro de `site/`), que cria `index.html`, `favicon.svg`, `robots.txt` e `sitemap.xml` a partir de `assets-src/index.src.html`.
- Imagem do link: `python3 assets-src/make_og.py`, que cria `og-image.jpg` (1200x630).
- WhatsApp: a variável `WHATSAPP_NUMBER`, no script do fim de `index.src.html`, está vazia na prévia. Quando o salão autorizar, use `"353830907063"` (o número do Google) ou outro que elas indicarem.
- Prévia: `PREVIEW = True` no `build.py` deixa o site com noindex.
- Horário (Treatwell): o objeto `HORAS` no script. Para testar, use `?t=HH:MM&d=N` (0 = domingo) e `?lang=pt`.
- Fotos (`img/`):
  - portfólio da galeria do salão no Treatwell, quase tudo da seção da Cris;
  - `salao.jpg`, da ficha do Google;
  - `na-cadeira.jpg`, `espelhos.jpg` e `salao-2.jpg`, das capas do Treatwell.
  - Nenhuma foto de criança e nenhuma foto da Luciana Julio (o lead antigo).
- Logo: o salão não tem logo público. `MARCA` é um monograma "B" em Rozha One, convertido em curvas, com a onda do papel de parede.

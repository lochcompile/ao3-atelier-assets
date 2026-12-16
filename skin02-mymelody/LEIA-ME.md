# Melody Picnic · Site Skin para o AO3 (My Melody kawaii)
Versão 0.2.0-exp (a v0.1.2 continua disponível) · 2026-12-10 · AO3 Skin Atelier

Toalha de piquenique xadrez rosa, morangos, nuvens e a My Melody com cestinha. Troca o logo do AO3, o banner, o fundo do site inteiro e a fonte (arredondada, do próprio aparelho). Cantos redondos, tags em pílula, menu em cápsula rosa.

## Arquivos
- `css/melody-picnic_v0.2.0_desktop.css`: skin principal **v0.2.0** (fundo rosa com bolinhas, sem branco cegador)
- `css/melody-picnic_desktop.css`: skin principal v0.1.2 (anterior, fundo branco)
- `css/melody-picnic_mobile.css`: skin filha para celular
- `mymelody_banner_*.jpg`, `mymelody_logo.png`, `ico_*.png`: imagens (o CSS já aponta para elas)
- `preview.jpg`: prévia (mockup com o CSS padrão do AO3, não é print do AO3 ao vivo)

## Como instalar
1. AO3 → Dashboard → **Skins** → **Create Site Skin**.
2. Título: `seunome · Melody Picnic` → cole `melody-picnic_desktop.css` → **Submit**.
3. Crie outra Site Skin: `seunome · Melody Picnic · Mobile`, cole `melody-picnic_mobile.css`. Em **Advanced**: marque **Parent only** e, em Media, só **only screen and (max-width: 42em)** → **Submit**.
4. Abra a skin principal → **Edit** → **Advanced** → **Add Parent Skin** → digite o nome da skin Mobile → **Update** → **Use**.

## Fonte
O AO3 proíbe fontes da internet (`@font-face`). A skin usa, em ordem: Sniglet (se estiver instalada no aparelho) → Hiragino Maru Gothic (iPhone/Mac) → Arial Rounded (Windows/Mac) → Varela Round/Nunito → `casual` (Android, letra de mão) → Trebuchet. No PC dá para instalar a Sniglet grátis (Google Fonts) e ela aparece no site todo. O logo e os enfeites já levam a fonte fofa dentro da imagem.

## Créditos
- Design e CSS: AO3 Skin Atelier. Fontes nas imagens: Sniglet, Hachi Maru Pop (SIL OFL).
- My Melody © Sanrio. Uso pessoal; evite deixar a skin pública.

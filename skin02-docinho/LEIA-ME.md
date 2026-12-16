# Docinho · Site Skin para o AO3 (rosinha kawaii, 3 versões)
Versão 0.2.0-exp · 2026-12-16 · AO3 Skin Atelier

Fofa e suave: fundo e cabeçalho em degradê, cantos bem arredondados, menu e tags em pílula, e coraçõezinhos ♡ e estrelinhas ✦ ★ nos títulos, nos cards e no rodapé. O fundo da página é um padrão miudinho de coraçõezinhos, estrelinhas e bolinhas.

**Novidade da v0.2:** chega de branco cegador. O fundo ganhou um rosa (ou lilás, ou pêssego) mais forte com o padrão, e a caixa do capítulo, os cards, os menus e os campos agora são tingidos com a cor da versão, em vez de brancos.

| Versão | Degradê | Enfeites |
|---|---|---|
| **Rosa Bebê** | rosa bebê → toque de lilás e pêssego | ♡ ✦ |
| **Lilás** | lilás → toque de rosa e azul-bebê | ✦ ♡ |
| **Pêssego** | pêssego → toque de rosa e mel | ♡ ★ |

## Arquivos
- `css/docinho-<versão>_desktop.css`: skin principal (escolha uma das três)
- `css/docinho-<versão>_mobile.css`: skin filha para celular, da mesma versão
- `padroes/`: os ladrilhos do padrão de fundo (o CSS aponta para eles no GitHub)
- `mockups/`: prévia de cada versão (mockup, não é um print do AO3)
- `tools/gerar.py`: gera os 6 CSS a partir das paletas e confere os contrastes; `tools/padrao.html` desenha os ladrilhos e `tools/mockup.html` é a página dos mockups

## Como instalar (Chrome no Android)
1. AO3 → Dashboard → **Skins** → **Create Site Skin**.
2. Título único (ex.: `seunome · Docinho Rosa Bebê`) → cole o `_desktop.css` da versão → **Submit**.
3. Crie outra Site Skin, `seunome · Docinho Rosa Bebê · Mobile`, com o `_mobile.css` da mesma versão. Em **Advanced**, marque **Parent only** e **only screen and (max-width: 42em)** → **Submit**.
4. Edite a skin principal → **Advanced** → **Add Parent Skin** → nome da skin Mobile → **Update** → **Use**.

Para trocar de versão depois, basta clicar **Use** na outra skin principal.

## Contrastes (WCAG, todos AA ou mais)
| Versão | texto/fundo | link/fundo | texto/botão | texto secundário |
|---|---|---|---|---|
| Rosa Bebê | 8.3 | 5.1 | 7.7 | 5.0 |
| Lilás | 8.3 | 5.7 | 7.6 | 5.3 |
| Pêssego | 8.0 | 4.8 | 8.0 | 5.1 |

## Limitações conhecidas
- Ainda não testada no AO3 de verdade: o AO3 pode recusar `linear-gradient` ou os enfeites em `content` ao salvar. Se recusar, a página continua legível (cores sólidas de reserva já estão no CSS).
- O padrão de fundo só carrega depois que este trabalho entra na branch `main` do repositório. Antes disso, o fundo aparece em rosa liso (sem os desenhos), mas sem branco.
- Se a fic tiver um Work Skin da autora (fonte ou cores próprias), ele pode mudar o capítulo. No AO3 dá para desligar em **Hide Creator's Style**.
- Fontes dependem do aparelho (o AO3 não permite fontes web).
- Os emojis dos mockups (laço, morango etc.) são só da prévia, não aparecem no AO3.

## Créditos
- Design e CSS: AO3 Skin Atelier.

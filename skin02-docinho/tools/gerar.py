"""Gera as 3 versões da skin Docinho (desktop + mobile) a partir de um molde.
Uso: python3 tools/gerar.py   (rode dentro de skin02-docinho/)
Também imprime os contrastes WCAG de cada paleta."""
from pathlib import Path

RAW = "https://raw.githubusercontent.com/lochcompile/ao3-atelier-assets/main/skin02-docinho"

VERSAO = "0.2.0-exp"
DATA = "2026-12-16"

PALETAS = {
    "rosa-bebe": dict(
        nome="Rosa Bebê", enfeite="\\2661", enfeite2="\\2726",   # ♡ ✦
        fundo1="#fff3f8", fundo2="#ffe3ee", fundo3="#fbe6ff",      # rosa → toque lilás
        papel="#fff0f6", leitura="#ffe6f0", base="#ffd6e6", motivo1="#ffb8d2", motivo2="#ffffff", motivo3="#f5c4f0", tinta="#4a2236", forte="#a3305d", visitado="#7d3f5f",
        acento="#f7b2cb", claro="#ffe6f0", borda="#f9cfe0", suave="#8a5a70",
        dest="#e9a0d8", grad_a="#ffc2d9", grad_b="#e6c9ff", grad_c="#ffd6c2",
    ),
    "lilas": dict(
        nome="Lilás", enfeite="\\2726", enfeite2="\\2661",           # ✦ ♡
        fundo1="#f8f3ff", fundo2="#ece2ff", fundo3="#ffe8f3",
        papel="#f7f1ff", leitura="#efe5ff", base="#e6d8ff", motivo1="#d2baff", motivo2="#ffffff", motivo3="#ffc6e0", tinta="#33224d", forte="#6a3aa3", visitado="#5d4a80",
        acento="#cdb2f2", claro="#f0e8ff", borda="#ddcdf7", suave="#6e5c8a",
        dest="#f2a9c9", grad_a="#d9c2ff", grad_b="#ffc9e0", grad_c="#c9d4ff",
    ),
    "pessego": dict(
        nome="Pêssego", enfeite="\\2661", enfeite2="\\2605",         # ♡ ★
        fundo1="#fff6ef", fundo2="#ffe6d6", fundo3="#ffe6ef",
        papel="#fff3ea", leitura="#ffe8da", base="#ffdac4", motivo1="#ffbf9e", motivo2="#ffffff", motivo3="#ffc2d2", tinta="#4a2a1e", forte="#a3402a", visitado="#7d4a3a",
        acento="#ffbe9c", claro="#ffeadd", borda="#fbd5c0", suave="#86604f",
        dest="#f7a8b8", grad_a="#ffd0b5", grad_b="#ffc6d6", grad_c="#ffe3b0",
    ),
}


DESKTOP = """/* ==========================================================
   AO3 Skin Atelier · Skin 02 · DOCINHO · versão {nome}
   v{versao} · {data} · EXPERIMENTAL
   Rosinha fofa: degradês suaves, cantos bem arredondados,
   coraçõezinhos e estrelinhas. Sem imagens: tudo é CSS.
   Camada de contraste completa (mesma lição da Big Kitty).
   Contrastes (WCAG): tinta/fundo {c_tinta} · link/fundo {c_forte} ·
   tinta/acento {c_acento} · texto secundário/branco {c_suave}.
   ========================================================== */

/* ---------- 1 · base ---------- */
body {{
  background: {base} url({raw}/padroes/docinho-{slug}_padrao.png) repeat;
  background-size: 120px 120px;  /* v0.2: padrão de coraçõezinhos e estrelinhas; se a imagem falhar, fica o rosa liso */
  color: {tinta};
  font-family: "Trebuchet MS", "Segoe UI", "Helvetica Neue", Arial, sans-serif;
}}
.toggled form, .dynamic form, .secondary, .dropdown {{
  background: {papel};
  color: {tinta};
}}
#outer, #inner, #main {{
  background: transparent;
  color: {tinta};
}}
a, a:link, a:visited:hover {{
  color: {forte};
}}
a:visited {{
  color: {visitado};
}}
a:hover, a:focus {{
  color: {tinta};
  background: {claro};
  border-radius: 8px;
}}
h1, h2, h3, h4, h5, h6, .heading {{
  color: {tinta};
  font-family: "Trebuchet MS", "Segoe UI", Arial, sans-serif;
}}
h2.heading:before, #main h2:before {{
  content: "{enfeite} ";
  color: {dest};
}}

/* ---------- 2 · cabeçalho em degradê ---------- */
#header {{
  background: {grad_a};
  background-image: linear-gradient(120deg, {grad_a} 0%, {grad_b} 50%, {grad_c} 100%);
  border-radius: 0 0 36px 36px;
  box-shadow: 0 6px 18px rgba(0,0,0,0.06);
  min-height: 0;
}}
#header .heading {{
  color: {tinta};
}}
#header .heading a, #header a, #header a:visited, #header .user a {{
  color: {tinta};
}}
#header .heading a:after {{
  content: " {enfeite}{enfeite2}{enfeite}";
  color: #ffffff;
  text-shadow: 0 1px 0 {forte};
}}
#header .logo {{
  border-radius: 50%;
  background: rgba(255,255,255,0.7);
}}
#greeting {{
  background: rgba(255,255,255,0.8);
  border-radius: 24px;
  padding: 0.25em 0.9em;
}}

/* ---------- 3 · menu em cápsula ---------- */
#header .primary {{
  background: rgba(255,255,255,0.75);
  background-image: none;
  box-shadow: 0 3px 10px rgba(0,0,0,0.05);
  border-radius: 40px;
  margin: 0 0.6em 0.6em;
}}
#header .primary a, #header .primary .open a, #header .primary .dropdown:hover a {{
  color: {tinta};
  font-weight: bold;
}}
#header .actions a:hover, #header .actions a:focus, #header .dropdown:hover a, #header .open a {{
  background: {acento};
  color: {tinta};
  border-radius: 30px;
}}
#header .menu, #small_login {{
  background: {papel};
  border: 2px solid {borda};
  border-radius: 22px;
  box-shadow: 0 8px 20px rgba(0,0,0,0.08);
}}
#header .primary .menu a, #header .dropdown .menu a {{
  color: {tinta};
  background: transparent;
}}
#header .dropdown .menu a:hover, #header .dropdown .menu a:focus {{
  background: {claro};
  color: {tinta};
}}
#header .search, #header #search input:focus {{
  color: {tinta};
}}
#header #search .text {{
  background: {papel};
  color: {tinta};
  border: 2px solid {borda};
  border-radius: 30px;
}}

/* ---------- 4 · dashboard ---------- */
#dashboard a, #dashboard span {{
  color: {tinta};
  border-radius: 20px;
}}
#dashboard a:hover {{
  background: {claro};
  color: {tinta};
}}
#dashboard .current {{
  background: {acento};
  color: {tinta};
  border-radius: 20px;
}}
#dashboard ul {{
  border-top: 2px dotted {acento};
}}
#dashboard, #dashboard.own {{
  border-top: 4px solid {acento};
  border-bottom: 4px solid {acento};  /* tira a borda #900 vermelha do AO3 */
  border-radius: 24px;
}}

/* ---------- 5 · caixas e cards ---------- */
.listbox, fieldset fieldset.listbox {{
  background: {claro};
  background-image: linear-gradient(180deg, {claro} 0%, {papel} 100%);
  border: none;
  border-radius: 28px;
}}
.listbox .index {{
  background: transparent;
}}
.listbox > .heading, .listbox .heading a:visited {{
  color: {tinta};
}}
li.blurb, fieldset, form dl {{
  border-color: {borda};
}}
li.blurb {{
  background: {papel};
  background-image: linear-gradient(180deg, {papel} 70%, {claro} 100%);
  border: 2px solid {borda};
  border-radius: 28px;
  box-shadow: 0 6px 16px rgba(0,0,0,0.05);
  margin-bottom: 1em;
}}
li.blurb .header .heading:before {{
  content: "{enfeite2} ";
  color: {dest};
}}
.blurb h4 a:link, .blurb h4 a:visited {{
  color: {forte};
}}
.own, .draft, .unread, .child, .unwrangled, .unreviewed {{
  background: {claro};
}}
.reading h4.viewed, .item dl.visibility, .annotation {{
  background: {claro};
  color: {tinta};
}}
.bookmark .count a {{
  color: {forte};
}}
dl.stats dt, dl.stats dd, .datetime, .blurb .datetime {{
  color: {suave};
}}

/* ---------- 6 · tags em pílula ---------- */
.tags li a.tag, .tags a.tag {{
  color: {tinta};
  background: {claro};
  border-radius: 20px;
  padding: 0.1em 0.7em;
}}
.tags .warnings a.tag {{
  background: {acento};
  color: {tinta};
  font-weight: bold;
}}
.tags .relationships a.tag:before {{
  content: "{enfeite} ";
  color: {forte};
}}
.tags li a.tag:hover {{
  background: {acento};
  color: {tinta};
}}
ul.required-tags li {{
  border-radius: 10px;
}}

/* ---------- 7 · avisos ---------- */
.notice, .comment_notice, .kudos_notice, ul.notes, .flash {{
  background: {papel};
  color: {tinta};
  border: 2px solid {acento};
  border-radius: 22px;
}}
.caution {{
  background: #fff6dc;
  color: {tinta};
  border: 2px solid #f3cf7a;
  border-radius: 22px;
}}
.error, .comment_error, .kudos_error, .alert.flash, .LV_invalid, #proxy-notice {{
  background: {claro};
  color: {tinta};
  border: 2px solid {forte};
  border-radius: 22px;
}}
.required, .delete a, span.delete {{
  color: {forte};
}}
.announcement .userstuff, .alert .userstuff, .qtip-content {{
  background: {papel};
  color: {tinta};
}}
.event .userstuff {{
  background: {acento};
  background-image: none;
  color: {tinta};
}}

/* ---------- 8 · botões ---------- */
.actions a, .actions a:link, .action, .action:link, .actions button, .actions input, input[type="submit"], button, .current, .actions label {{
  background: {claro};
  background-image: linear-gradient(180deg, {papel} 0%, {claro} 100%);
  color: {tinta};
  border: 2px solid {borda};
  border-radius: 30px;
  box-shadow: none;
}}
.actions a:visited, .action:visited, .action a:link, .action a:visited {{
  color: {tinta};
}}
.actions a:hover, .actions button:hover, .actions input:hover, .actions a:focus, .actions button:focus, .actions input:focus, label.action:hover, .action:hover, .action:focus {{
  background: {acento};
  background-image: none;
  color: {tinta};
  border-color: {acento};
}}
.actions a:active, .current, a.current, a:link.current, .current a:visited {{
  background: {acento};
  background-image: none;
  color: {tinta};
  border-color: {acento};
}}
#new_kudo input[type="submit"], #kudo_submit {{
  background: {acento};
  background-image: linear-gradient(120deg, {grad_a} 0%, {grad_b} 100%);
  font-weight: bold;
}}

/* ---------- 9 · formulários ---------- */
input, select, textarea {{
  background: {papel};
  color: {tinta};
  border: 2px solid {borda};
  border-radius: 16px;
}}
.filters .expander, .post .required .warnings, dd.required, .required .autocomplete, .autocomplete .notice {{
  color: {tinta};
}}
.autocomplete div.dropdown ul {{
  background: {papel};
  color: {tinta};
  border-radius: 16px;
}}
.autocomplete .dropdown ul li:hover, .autocomplete .dropdown li.selected {{
  background: {acento};
  background-image: none;
  color: {tinta};
}}

/* ---------- 10 · leitura ---------- */
#chapters .userstuff, .preface .userstuff {{
  background: {leitura};  /* v0.2: nada de branco cegador na leitura */
  color: {tinta};
  font-family: Georgia, "Times New Roman", serif;
  line-height: 1.7;
  border-radius: 30px;
  padding: 1.5em 2em;
  box-shadow: 0 6px 18px rgba(0,0,0,0.05);
}}
.userstuff hr {{
  border: none;
  border-top: 3px dotted {acento};
}}
.comment h4.byline {{
  background: {claro};
  color: {tinta};
  border-radius: 18px;
}}

/* ---------- 11 · rodapé e modais ---------- */
#footer {{
  background: {grad_b};
  background-image: linear-gradient(120deg, {grad_c} 0%, {grad_a} 50%, {grad_b} 100%);
  color: {tinta};
  border-radius: 36px 36px 0 0;
  border-top: none;
}}
#footer a, #footer button, #footer .heading {{
  color: {tinta};
}}
#footer .heading:before {{
  content: "{enfeite2} ";
}}
#modal, #tos_prompt, #ui-datepicker-div {{
  background: {papel};
  color: {tinta};
  border-radius: 24px;
}}

/* ---------- 12 · foco visível ---------- */
a:focus, button:focus, input:focus, select:focus, textarea:focus {{
  outline: 3px solid {forte};
  outline-offset: 2px;
}}
"""

MOBILE = """/* ==========================================================
   DOCINHO · versão {nome} · skin filha MOBILE · v{versao} · {data}
   Instalar como skin separada, marcar "Parent only" e a mídia
   "only screen and (max-width: 42em)"; depois adicioná-la como
   Parent Skin da Docinho {nome} principal.
   No celular: menu em cápsula na largura toda, cards e capítulo
   com margem menor para sobrar espaço de leitura.
   ========================================================== */
#header {{
  border-radius: 0 0 28px 28px;
  padding-bottom: 0.4em;
}}
#header .primary {{
  margin: 0.3em 0.4em 0;
  border-radius: 28px;
}}
li.blurb {{
  border-radius: 22px;
  padding: 0.8em;
}}
.tags li a.tag, .tags a.tag {{
  line-height: 1.9;
}}
#chapters .userstuff, .preface .userstuff {{
  padding: 1em 1.1em;
  border-radius: 22px;
}}
.actions a, .actions input, input[type="submit"], button {{
  padding: 0.35em 0.9em;
}}
#footer {{
  border-radius: 28px 28px 0 0;
}}
"""

def lum(h):
    h = h.lstrip("#"); r, g, b = (int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)

def contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return round((la + 0.05) / (lb + 0.05), 1)

if __name__ == "__main__":
    base = Path(__file__).resolve().parent.parent
    for slug, p in PALETAS.items():
        c = dict(
            c_tinta=min(contraste(p["tinta"], p[k]) for k in ("base", "motivo1", "leitura")),
            c_forte=min(contraste(p["forte"], p[k]) for k in ("base", "leitura", "papel", "claro")),
            c_acento=contraste(p["tinta"], p["acento"]),
            c_suave=contraste(p["suave"], p["papel"]),
        )
        extra = min(contraste(p["tinta"], p[k]) for k in ("grad_a", "grad_b", "grad_c"))
        print(f"{slug:10} {c}  tinta/degradê-cabeçalho {extra}")
        ctx = dict(p, **c, versao=VERSAO, data=DATA, raw=RAW, slug=slug)
        (base / "css" / f"docinho-{slug}_desktop.css").write_text(DESKTOP.format(**ctx))
        (base / "css" / f"docinho-{slug}_mobile.css").write_text(MOBILE.format(**ctx))

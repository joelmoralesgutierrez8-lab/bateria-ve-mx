"""Genera la versión LaTeX del extenso técnico a partir de docs/extenso_bateria_ve_mx.html.

Uso, desde la raíz del proyecto (requiere pandoc >= 3 en el PATH):
    python -m modelos.generar_extenso
    python -m modelos.generar_extenso_latex

Salida: docs/latex/extenso_bateria_ve_mx.tex y docs/latex/figuras/*.png
Compilar con XeLaTeX (dos pasadas, por el índice):
    cd docs/latex && xelatex extenso_bateria_ve_mx.tex && xelatex extenso_bateria_ve_mx.tex
En Overleaf: sube la carpeta docs/latex y elige Menu, Compiler = XeLaTeX.

El HTML sigue siendo la fuente: este script solo lo traduce. Si cambias resultados, regenera primero el HTML.
"""
from __future__ import annotations

import base64
import hashlib
import re
import subprocess
import sys
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString

RAIZ = Path(__file__).resolve().parents[1]
HTML = RAIZ / "docs" / "extenso_bateria_ve_mx.html"
FIGS = RAIZ / "resultados" / "figuras"
SALIDA = RAIZ / "docs" / "latex"

# ------------------------------------------------------------------ preámbulo
PREAMBULO = r"""\documentclass[11pt,letterpaper,oneside]{report}
% Compilar con XeLaTeX o LuaLaTeX.
\usepackage{fontspec}
\IfFileExists{spanish.ldf}
  {\usepackage[spanish,es-noshorthands,es-tabla]{babel}}
  {\usepackage{polyglossia}\setmainlanguage{spanish}}
\usepackage{amsmath}
\usepackage{unicode-math}
\setmainfont{TeX Gyre Pagella}[Scale=1.0]
\setsansfont{DejaVu Sans}[Scale=0.88]
\setmonofont{DejaVu Sans Mono}[Scale=0.8]
\IfFontExistsTF{TeX Gyre Pagella Math}{\setmathfont{TeX Gyre Pagella Math}}{\setmathfont{Latin Modern Math}}
% Caracteres que Pagella no trae (subíndices, flechas, griego en texto)
\newfontfamily\respaldo{DejaVu Serif}[Scale=0.88]
\usepackage{newunicodechar}
\newcommand{\resp}[1]{{\respaldo #1}}
@@UNICODE@@
\usepackage[margin=2.3cm,headheight=14pt]{geometry}
\usepackage{graphicx,float}
\usepackage{longtable,booktabs,array,calc}
\usepackage[table]{xcolor}
\usepackage[most]{tcolorbox}
\usepackage{enumitem}
\usepackage{fancyhdr}
\usepackage{titlesec}
\usepackage{caption}
\usepackage[hidelinks]{hyperref}
\usepackage{etoolbox}

\definecolor{guinda}{HTML}{6C1D45}
\definecolor{azul}{HTML}{1F4E79}
\definecolor{azulclaro}{HTML}{EAF1F8}
\definecolor{rojo}{HTML}{A4262C}
\definecolor{rojoclaro}{HTML}{FBEDEE}
\definecolor{grisclaro}{HTML}{F3F2EF}

\titleformat{\chapter}[hang]{\raggedright\Huge\bfseries\color{guinda}}{\thechapter\hspace{12pt}}{0pt}{}
\titlespacing*{\chapter}{0pt}{-10pt}{18pt}
\titleformat{\section}{\raggedright\Large\bfseries\color{guinda}}{\thesection}{10pt}{}
\titleformat{\subsection}{\raggedright\large\bfseries}{\thesubsection}{8pt}{}
\setcounter{secnumdepth}{2}
\setcounter{tocdepth}{1}

\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\color{guinda}¿Adónde van las baterías?}
\fancyhead[R]{\small\nouppercase{\leftmark}}
\fancyfoot[C]{\small\thepage}
\renewcommand{\headrulewidth}{0.4pt}

\setlength{\emergencystretch}{3em}
\AtBeginDocument{\let\guionbajo\_\renewcommand{\_}{\guionbajo\allowbreak}}
\setlength{\parindent}{0pt}\setlength{\parskip}{6pt plus 2pt}
\setlist{itemsep=2pt,topsep=4pt}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\captionsetup{font=small,labelformat=empty}
\setkeys{Gin}{width=\linewidth,height=0.42\textheight,keepaspectratio}
\AtBeginEnvironment{longtable}{\footnotesize}
\renewcommand{\arraystretch}{1.15}
\setlength{\LTpre}{6pt}\setlength{\LTpost}{2pt}
\newcounter{none}\def\LTcaptype{none}

\newtcolorbox{caja}[2]{enhanced,breakable,colback=#1,colframe=#2,coltitle=white,
  fonttitle=\bfseries\small,arc=2mm,boxrule=0.6pt,left=8pt,right=8pt,top=6pt,bottom=6pt}
\newcommand{\cajaclave}[1]{\begin{tcolorbox}[enhanced,breakable,colback=azulclaro,colframe=azul,coltitle=white,fonttitle=\bfseries\small,arc=2mm,boxrule=0.6pt,title={#1}]}
\newcommand{\cajadefin}[1]{\begin{tcolorbox}[enhanced,breakable,colback=white,colframe=azul,coltitle=azul,colbacktitle=white,fonttitle=\bfseries\small,arc=2mm,boxrule=1.2pt,title={#1}]}
\newcommand{\cajaejemplo}[1]{\begin{tcolorbox}[enhanced,breakable,colback=grisclaro,colframe=gray!70,coltitle=white,fonttitle=\bfseries\small,arc=2mm,boxrule=0.6pt,title={#1}]}
\newcommand{\cajaalerta}[1]{\begin{tcolorbox}[enhanced,breakable,colback=rojoclaro,colframe=rojo,coltitle=white,fonttitle=\bfseries\small,arc=2mm,boxrule=0.6pt,title={#1}]}
\newcommand{\cajasintitulo}{\begin{tcolorbox}[enhanced,breakable,colback=azulclaro,colframe=azul,arc=2mm,boxrule=0.6pt]}

\begin{document}
"""

FILTRO_LUA = r"""
local function tex(s) return pandoc.RawBlock('latex', s) end
function Div(el)
  if el.classes:includes('rawlatex') then
    return tex(el.attributes['tex'])
  end
  for _, tipo in ipairs({'clave', 'defin', 'ejemplo', 'alerta'}) do
    if el.classes:includes('caja-' .. tipo) then
      local titulo, cuerpo = nil, {}
      for _, b in ipairs(el.content) do
        if b.t == 'Div' and b.classes:includes('titulo') then
          titulo = pandoc.write(pandoc.Pandoc(b.content), 'latex'):gsub('%s+$', '')
        else
          table.insert(cuerpo, b)
        end
      end
      local abre = titulo and ('\\caja' .. tipo .. '{' .. titulo .. '}') or '\\cajasintitulo'
      local out = {tex(abre)}
      for _, b in ipairs(cuerpo) do table.insert(out, b) end
      table.insert(out, tex('\\end{tcolorbox}'))
      return out
    end
  end
end
function Table(tbl)
  -- anchos proporcionales al texto más largo de cada columna (si la tabla no cabe con columnas l)
  local n = #tbl.colspecs
  local largo = {}
  for i = 1, n do largo[i] = 3 end
  local function mide(rows)
    for _, r in ipairs(rows) do
      for i, c in ipairs(r.cells) do
        if i <= n then
          local l = utf8.len(pandoc.utils.stringify(c.contents)) or 0
          if l > largo[i] then largo[i] = l end
        end
      end
    end
  end
  mide(tbl.head.rows)
  for _, b in ipairs(tbl.bodies) do mide(b.body) end
  local total = 0
  for i = 1, n do total = total + largo[i] end
  if total <= 95 then return nil end
  local pesos, suma = {}, 0
  for i = 1, n do pesos[i] = math.max(math.min(largo[i], 60), 6); suma = suma + pesos[i] end
  for i = 1, n do tbl.colspecs[i] = {tbl.colspecs[i][1], 0.97 * pesos[i] / suma} end
  return tbl
end
function Figure(el)
  -- figuras flotantes fijas en su lugar
  local s = pandoc.write(pandoc.Pandoc({el}), 'latex')
  s = s:gsub('\\begin{figure}', '\\begin{figure}[H]', 1)
  return tex(s)
end
"""


def raw(soup, codigo):
    d = soup.new_tag("div", attrs={"class": "rawlatex", "data-tex": codigo})
    d.string = "x"
    return d


def esc(t):
    """Escapa texto plano para LaTeX (portada y KPIs se arman a mano)."""
    rep = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
           "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
    return "".join(rep.get(c, c) for c in t)


def limpia(t):
    return re.sub(r"\s+", " ", t).strip()


def main() -> None:
    if not HTML.exists():
        sys.exit("Falta docs/extenso_bateria_ve_mx.html: corre antes python -m modelos.generar_extenso")
    soup = BeautifulSoup(HTML.read_text(encoding="utf-8"), "html.parser")
    (SALIDA / "figuras").mkdir(parents=True, exist_ok=True)

    # --- figuras: el HTML las trae en base64; se identifican por su huella contra resultados/figuras
    huellas = {hashlib.sha256(p.read_bytes()).hexdigest(): p.name for p in FIGS.glob("*.png")}
    for img in soup.find_all("img"):
        src = img.get("src", "")
        if not src.startswith("data:image"):
            img.decompose()
            continue
        datos = base64.b64decode(src.split(",", 1)[1])
        nombre = huellas.get(hashlib.sha256(datos).hexdigest())
        if nombre is None:                     # logo u otra imagen incrustada: se omite
            img.decompose()
            continue
        (SALIDA / "figuras" / nombre).write_bytes(datos)
        img["src"] = f"figuras/{nombre}"

    main_ = soup.find("main")
    # --- portada
    port = main_.find("header", class_="portada")
    g = lambda c: limpia(port.find(class_=c).get_text(" ")) if port.find(class_=c) else ""
    personas = [limpia(p.find("b").get_text()) for p in port.find_all(class_="persona")]
    portada = (r"\begin{titlepage}\centering" "\n"
               r"{\large\bfseries " + esc(g("inst")) + r"\par}\vspace{2pt}" "\n"
               r"{\normalsize " + esc(g("campus")) + r"\par}\vspace{4pt}" "\n"
               r"{\small " + esc(g("prog")) + r"\par}\vspace{3.2cm}" "\n"
               r"{\color{guinda}\rule{\linewidth}{1.2pt}\par}\vspace{14pt}" "\n"
               r"{\Huge\bfseries\color{guinda} " + esc(limpia(port.find("h1").get_text())) + r"\par}\vspace{14pt}" "\n"
               r"{\large " + esc(g("lema")) + r"\par}\vspace{10pt}" "\n"
               r"{\color{guinda}\rule{\linewidth}{1.2pt}\par}\vspace{10pt}" "\n"
               r"{\normalsize\itshape " + esc(g("tipo")) + r"\par}\vfill" "\n"
               r"{\large\bfseries " + r"\\ ".join(esc(p) for p in personas) + r"\par}\vspace{1.2cm}" "\n"
               r"{\small " + esc(g("pie")) + r"\par}" "\n"
               r"\end{titlepage}" "\n\\tableofcontents\n")
    port.decompose()

    # --- tablero: KPIs y fases como tablas
    kpis = main_.find(class_="kpis")
    if kpis:
        filas = "".join(f"<tr><td><b>{k.find(class_='v').get_text()}</b></td><td>{k.find(class_='e').get_text()}</td>"
                        f"<td>{k.find(class_='d').get_text()}</td></tr>" for k in kpis.find_all(class_="kpi"))
        kpis.replace_with(BeautifulSoup(f"<table><thead><tr><th>Valor</th><th>Qué mide</th><th>Detalle</th></tr></thead>"
                                        f"<tbody>{filas}</tbody></table>", "html.parser"))
    fases = main_.find(class_="fases")
    if fases:
        filas = ""
        for f in fases.find_all(class_="fase"):
            b = f.find("b"); t = b.get_text(); b.decompose()
            filas += f"<tr><td><b>{t}</b></td><td>{f.get_text()}</td></tr>"
        fases.replace_with(BeautifulSoup(f"<table><thead><tr><th>Fase</th><th>Contenido</th></tr></thead>"
                                         f"<tbody>{filas}</tbody></table>", "html.parser"))
    for x in main_.find_all(class_="leyenda-cajas"):
        x.decompose()

    # --- cajas
    for c in main_.find_all("div", class_="caja"):
        tipo = next((t for t in ("clave", "defin", "ejemplo", "alerta") if t in c["class"]), "clave")
        c["class"] = [f"caja-{tipo}"]
        t = c.find("div", class_="t", recursive=False)
        if t:
            t.name = "div"; t["class"] = ["titulo"]
        cc = c.find("div", class_="c", recursive=False)
        if cc:
            cc.unwrap()

    # --- encabezados: partes, capítulos (numerados en la Parte II), secciones
    en_parte2 = False
    apendice = False
    for h in main_.find_all(["h2", "h3", "h4"]):
        clases = h.get("class", [])
        if "parte" in clases:
            titulo = limpia(h.get_text())
            en_parte2 = "Parte II" in titulo
            if not en_parte2:                       # Parte I y Planteamiento: capítulos sin número
                h.name = "h1"; h["class"] = ["unnumbered"]
                h.string = titulo.replace("Parte I · ", "")
            else:
                h.replace_with(raw(soup, r"\part*{" + esc(titulo) + r"}\addcontentsline{toc}{part}{" + esc(titulo) + "}"))
            continue
        if "cap" in clases:
            num = h.find(class_="num")
            if num:
                if num.get_text().strip().isalpha() and not apendice:
                    h.insert_before(raw(soup, r"\appendix"))
                    apendice = True
                num.decompose()
            h.name = "h1"
            continue
        texto = limpia(h.get_text())
        texto2 = re.sub(r"^([A-Z]?\d+(\.\d+)*|[A-Z]\.\d+)\s+", "", texto)
        if texto2 != texto:
            h.clear(); h.append(texto2)
        h.name = {"h3": "h2", "h4": "h3"}[h.name]
        if not en_parte2:
            h["class"] = h.get("class", []) + ["unnumbered"]

    # tablero e "id=figuras" quedan sin número; el resto de Parte I también
    # --- matemáticas: \( \) y $$ $$ -> fichas que sobreviven a pandoc
    formulas = []

    def ficha(m, disp):
        formulas.append((m, disp))
        return f"QXFORMULA{len(formulas) - 1:05d}QX"

    for s in list(main_.find_all(string=True)):
        if isinstance(s, NavigableString) and ("\\(" in s or "$$" in s):
            nuevo = re.sub(r"\$\$(.+?)\$\$", lambda m: ficha(m.group(1), True), str(s), flags=re.S)
            nuevo = re.sub(r"\\\((.+?)\\\)", lambda m: ficha(m.group(1), False), nuevo, flags=re.S)
            s.replace_with(nuevo)

    html = str(main_)
    entrada = SALIDA / "_intermedio.html"
    entrada.write_text(html, encoding="utf-8")
    lua = SALIDA / "_filtro.lua"
    lua.write_text(FILTRO_LUA, encoding="utf-8")
    cuerpo = subprocess.run(["pandoc", str(entrada), "-f", "html", "-t", "latex", "--top-level-division=chapter",
                             "--lua-filter", str(lua), "--wrap=preserve"],
                            check=True, capture_output=True, text=True, encoding="utf-8").stdout
    entrada.unlink(); lua.unlink()

    def devuelve(m):
        f, disp = formulas[int(m.group(1))]
        return (r"\[" + f + r"\]") if disp else (r"\(" + f + r"\)")
    cuerpo = re.sub(r"QXFORMULA(\d{5})QX", devuelve, cuerpo)
    # hipervínculos internos del HTML que ya no aplican
    cuerpo = re.sub(r"\\hyperref\[([^\]]*)\]\{([^}]*)\}", r"\2", cuerpo)
    # encabezado de página correcto en los capítulos sin número
    cuerpo = re.sub(r"(\\addcontentsline\{toc\}\{chapter\}\{([^}]*)\})", r"\1\\markboth{\2}{\2}", cuerpo)

    # caracteres que Pagella no tiene: se dibujan con DejaVu Serif fuera de las fórmulas
    texto_plano = re.sub(r"\\\[.*?\\\]|\\\(.*?\\\)", "", cuerpo, flags=re.S) + portada
    raros = sorted({c for c in texto_plano if ord(c) > 0x24F and c not in "–—‘’“”…·•€"})
    uni = "\n".join(rf"\newunicodechar{{{c}}}{{\resp{{{c}}}}}" for c in raros)

    tex = PREAMBULO.replace("@@UNICODE@@", uni) + portada + cuerpo + "\n\\end{document}\n"
    destino = SALIDA / "extenso_bateria_ve_mx.tex"
    destino.write_text(tex, encoding="utf-8")
    print(f"Listo: {destino.relative_to(RAIZ)} ({len(formulas)} fórmulas, "
          f"{len(list((SALIDA / 'figuras').glob('*.png')))} figuras)")


if __name__ == "__main__":
    main()

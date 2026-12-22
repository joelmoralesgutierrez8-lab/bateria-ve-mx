# Extenso en LaTeX

Copia en LaTeX de `docs/extenso_bateria_ve_mx.html`, con el mismo contenido, fórmulas, tablas y figuras.

- `extenso_bateria_ve_mx.tex`: fuente LaTeX (un solo archivo).
- `figuras/`: las 9 gráficas de `resultados/figuras/`.
- `extenso_bateria_ve_mx.pdf`: versión ya compilada.

**Compilar** con XeLaTeX o LuaLaTeX (usa `fontspec` y `unicode-math`), dos pasadas por el índice:

```
cd docs/latex
xelatex extenso_bateria_ve_mx.tex
xelatex extenso_bateria_ve_mx.tex
```

En Overleaf: sube esta carpeta y elige Menú, Compilador = XeLaTeX.

**Regenerar** después de cambiar resultados (requiere pandoc 3 y `beautifulsoup4`):

```
python -m modelos.generar_extenso          # primero el HTML
python -m modelos.generar_extenso_latex    # luego el .tex
```

El HTML sigue siendo la fuente principal; este archivo se genera desde él.

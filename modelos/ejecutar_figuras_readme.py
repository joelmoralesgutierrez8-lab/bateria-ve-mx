"""Gráficas editoriales para el README en resultados/figuras/readme/.

Uso (desde la raíz):
    python -m modelos.ejecutar_figuras_readme

Lee exclusivamente los archivos versionados en resultados/ y config/ (sin inventar datos)
y genera seis figuras en alta resolución (240 dpi) con estética editorial sobria
(papel marfil claro, acento institucional guinda del IPN y paleta apta para daltonismo):

  01_hero_panorama_mx.png          Panorama nacional: retiros 2024–2040, brecha SEMARNAT y destino 2035
  02_mapa_clima_retiros_mx.png     Distribución espacial de las 32 capitales y 3 minas + curva de Arrhenius
  03_segunda_vida_y_retraso.png    Reciclaje retrasado (0/50/100%), margen 80→70% por celda y umbral 80 vs. 70%
  04_duelo_modelos_y_soh.png       Comparación MASE de 6 modelos de ventas y transferencia térmica del MLP SoH
  05_carbono_sobol_y_breakeven.png Ciclo de vida CO2e/km por escenario de red e índices globales de Sobol
  06_weibull_celda_a_flota.png     Supervivencia adimensional t/eta (laboratorio) y S(t)/h(t) de flota por clima
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.gridspec as gridspec
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd
import yaml

from modelos.vida_util import weibull as W

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "resultados" / "figuras" / "readme"

# Paleta editorial institucional (papel marfil claro + guinda IPN + azul petróleo + tonos sobrios)
BG = "#FAF9F6"
PANEL = "#FFFFFF"
BORDE = "#D8D4CC"
REJILLA = "#EAE7E0"
TEXTO = "#16191D"
TEXTO2 = "#4B525C"
MUTED = "#767D87"

GUINDA = "#6C1D45"
AZUL = "#1B4E75"
TEAL = "#1B7A68"
OCRE = "#C47A1C"
TERRACOTA = "#B33939"
CIRUELA = "#5B4B8A"
PIZARRA = "#6B7280"

CORTOS = {
    "Ciudad de México": "CDMX",
    "México": "Estado de México",
    "Coahuila de Zaragoza": "Coahuila",
    "Michoacán de Ocampo": "Michoacán",
    "Veracruz de Ignacio de la Llave": "Veracruz",
    "Baja California": "B.C.",
    "Baja California Sur": "B.C.S.",
    "San Luis Potosí": "S.L.P.",
    "Quintana Roo": "Q. Roo",
    "Nuevo León": "Nuevo León",
}


def configurar_rc() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "text.color": TEXTO,
            "axes.labelcolor": TEXTO2,
            "xtick.color": TEXTO2,
            "ytick.color": TEXTO2,
            "axes.edgecolor": BORDE,
            "figure.facecolor": BG,
            "axes.facecolor": PANEL,
            "savefig.facecolor": BG,
            "savefig.edgecolor": BG,
        }
    )


def estilizar_eje(ax: plt.Axes, grid_axis: str = "y") -> None:
    ax.set_facecolor(PANEL)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ax.spines[lado].set_color(BORDE)
        ax.spines[lado].set_linewidth(0.95)
    ax.tick_params(colors=TEXTO2, labelsize=8.7, length=3.5, width=0.85)
    ax.grid(False)
    if grid_axis in ("x", "y", "both"):
        ax.grid(axis=grid_axis, color=REJILLA, linewidth=0.85, linestyle="-")
    ax.set_axisbelow(True)


def encabezado_figura(fig: plt.Figure, kicker: str, titulo: str, subtitulo: str, pie: str) -> None:
    # Filete superior institucional en guinda (estética editorial)
    fig.add_artist(
        mpatches.Rectangle((0.03, 0.982), 0.94, 0.005, transform=fig.transFigure, facecolor=GUINDA, edgecolor="none")
    )
    fig.text(0.03, 0.955, kicker.upper(), fontsize=8.2, fontweight="bold", color=GUINDA)
    fig.text(0.03, 0.916, titulo, fontsize=15.0, fontweight="bold", color=TEXTO)
    fig.text(0.03, 0.883, subtitulo, fontsize=9.3, color=TEXTO2)
    fig.add_artist(
        mpatches.Rectangle((0.03, 0.036), 0.94, 0.0012, transform=fig.transFigure, facecolor=BORDE, edgecolor="none")
    )
    fig.text(0.03, 0.015, pie, fontsize=7.8, color=MUTED)
    fig.text(
        0.97,
        0.015,
        "bateria-ve-mx · Instituto Politécnico Nacional · semilla 42",
        fontsize=7.8,
        color=MUTED,
        ha="right",
    )


def tarjeta_kpi(
    ax: plt.Axes,
    valor: str,
    titulo: str,
    detalle: str,
    acento: str,
) -> None:
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    caja = mpatches.FancyBboxPatch(
        (0.01, 0.06),
        0.98,
        0.88,
        boxstyle="round,pad=0.015,rounding_size=0.05",
        facecolor=PANEL,
        edgecolor=BORDE,
        linewidth=1.0,
    )
    ax.add_patch(caja)
    barra = mpatches.Rectangle((0.01, 0.06), 0.022, 0.88, facecolor=acento, edgecolor="none")
    ax.add_patch(barra)
    ax.text(0.075, 0.65, valor, fontsize=17.0, fontweight="bold", color=acento, va="center")
    ax.text(0.075, 0.35, titulo, fontsize=8.8, fontweight="bold", color=TEXTO, va="center")
    ax.text(0.075, 0.16, detalle, fontsize=7.6, color=TEXTO2, va="center")


def kaplan_meier(t: np.ndarray, evento: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    orden = np.argsort(t)
    t_ord, e_ord = np.asarray(t)[orden], np.asarray(evento)[orden]
    n, s, xs, ys = len(t_ord), 1.0, [0.0], [1.0]
    for i, (ti, ei) in enumerate(zip(t_ord, e_ord)):
        if ei:
            xs += [ti, ti]
            ys += [s, s * (1.0 - 1.0 / (n - i))]
            s *= 1.0 - 1.0 / (n - i)
    return np.array(xs), np.array(ys), t_ord[e_ord == 0]


# ---------------------------------------------------------------------------
# Figura 1: Panorama nacional 2024-2040, asimetría SEMARNAT y destino 2035
# ---------------------------------------------------------------------------
def fig_01_hero(salida: Path) -> None:
    ret = pd.read_csv(RAIZ / "resultados/fase3/retiros_eol_anual.csv")
    brecha_res = json.loads((RAIZ / "resultados/brecha/resumen.json").read_text(encoding="utf-8"))
    dest = pd.read_csv(RAIZ / "resultados/segunda_vida/destino_nacional.csv")
    dest_35 = dest[(dest["margen_minimo"] == 0.2) & (dest["anio"] == 2035)]

    fig = plt.figure(figsize=(16, 8.7), facecolor=BG)
    encabezado_figura(
        fig,
        "Panorama nacional · Línea 2 · Gestión de baterías de vehículos eléctricos e híbridos",
        "Fin de vida de baterías automotrices en México: proyección 2024–2040 y brecha de infraestructura",
        "Estimación por cohortes (BEV, PHEV y HEV), capacidad autorizada ante SEMARNAT y clasificación de destino en 2035",
        "Fuentes: INEGI RAIAVL (2016–2026), SEMARNAT (937 autorizaciones), CALCE, NASA POWER y GREET · Escenario base (P50)",
    )

    # Banda superior de 4 indicadores clave
    gs_kpi = gridspec.GridSpec(1, 4, left=0.03, right=0.97, top=0.850, bottom=0.720, wspace=0.14)
    tarjeta_kpi(
        fig.add_subplot(gs_kpi[0, 0]),
        "11,356 t/año",
        "Baterías retiradas en 2035",
        "39,223 t acumuladas (2026–2035) · ~400 mil paquetes",
        AZUL,
    )
    tarjeta_kpi(
        fig.add_subplot(gs_kpi[0, 1]),
        "0 t/año",
        "Reciclaje autorizado de litio",
        "32 de 32 entidades en déficit · 56 permisos de acopio",
        TERRACOTA,
    )
    tarjeta_kpi(
        fig.add_subplot(gs_kpi[0, 2]),
        "88.2 %",
        "Apto para reúso o 2.ª vida (2035)",
        "100% excluyendo HEV · pospone 3–7 años el reciclaje",
        TEAL,
    )
    tarjeta_kpi(
        fig.add_subplot(gs_kpi[0, 3]),
        "−45.4 % CO₂e",
        "BEV frente a gasolina (red actual)",
        "P(BEV < gasolina) = 99.5% · equilibrio en 26,781 km",
        GUINDA,
    )

    gs_main = gridspec.GridSpec(
        2,
        2,
        left=0.06,
        right=0.965,
        top=0.672,
        bottom=0.095,
        width_ratios=[1.48, 1.0],
        height_ratios=[1.0, 1.08],
        wspace=0.22,
        hspace=0.42,
    )

    # Panel izquierdo: flujo anual de retiros 2024-2040
    ax_ola = fig.add_subplot(gs_main[:, 0])
    estilizar_eje(ax_ola, "y")

    ret_24 = ret[ret["anio"] >= 2024]
    piv = (
        ret_24[ret_24["escenario"] == "base"]
        .pivot(index="anio", columns="tipo", values="toneladas_p50")
        .fillna(0)
    )
    anios = piv.index.to_numpy()
    hev = piv["HEV"].to_numpy()
    phev = piv["PHEV"].to_numpy()
    bev = piv["BEV"].to_numpy()

    tot_esc = (
        ret_24.groupby(["escenario", "anio"])[["toneladas_p5", "toneladas_p50", "toneladas_p95"]]
        .sum()
        .reset_index()
    )
    base_tot = tot_esc[tot_esc["escenario"] == "base"].sort_values("anio")
    alto_tot = tot_esc[tot_esc["escenario"] == "alto"].sort_values("anio")
    bajo_tot = tot_esc[tot_esc["escenario"] == "bajo"].sort_values("anio")

    ax_ola.fill_between(
        base_tot["anio"],
        base_tot["toneladas_p5"],
        base_tot["toneladas_p95"],
        color=AZUL,
        alpha=0.11,
        linewidth=0,
        label="Base: banda 90% (P5–P95)",
        zorder=1,
    )
    ax_ola.fill_between(anios, 0, hev, color=TERRACOTA, alpha=0.58, label="HEV (base P50)", zorder=2)
    ax_ola.fill_between(anios, hev, hev + phev, color=OCRE, alpha=0.56, label="PHEV (base P50)", zorder=2)
    ax_ola.fill_between(
        anios,
        hev + phev,
        hev + phev + bev,
        color=AZUL,
        alpha=0.45,
        label="BEV (base P50)",
        zorder=2,
    )

    ax_ola.plot(base_tot["anio"], base_tot["toneladas_p50"], color=TEXTO, lw=2.3, zorder=4)
    ax_ola.plot(
        alto_tot["anio"],
        alto_tot["toneladas_p50"],
        color=GUINDA,
        lw=1.9,
        ls="--",
        label="Escenario alto (P50)",
        zorder=5,
    )
    ax_ola.plot(
        bajo_tot["anio"],
        bajo_tot["toneladas_p50"],
        color=TEAL,
        lw=1.9,
        ls=":",
        label="Escenario bajo (P50)",
        zorder=5,
    )

    y_35 = float(base_tot.loc[base_tot["anio"] == 2035, "toneladas_p50"].iloc[0])
    y_30 = float(base_tot.loc[base_tot["anio"] == 2030, "toneladas_p50"].iloc[0])
    ax_ola.axvline(2035, color=GUINDA, lw=1.1, ls="--", alpha=0.55, zorder=3)
    ax_ola.scatter(
        [2030, 2035, 2040],
        [y_30, y_35, base_tot["toneladas_p50"].iloc[-1]],
        s=46,
        color=TEXTO,
        edgecolor=PANEL,
        lw=1.1,
        zorder=6,
    )

    ax_ola.annotate(
        "2030: 2,137 t\n(vehículos ya vendidos)",
        xy=(2030, y_30),
        xytext=(2026.0, 14000),
        fontsize=8.4,
        color=TEXTO,
        bbox={"boxstyle": "round,pad=0.35", "fc": PANEL, "ec": BORDE, "alpha": 0.96},
        arrowprops={"arrowstyle": "->", "color": TEXTO2, "lw": 1.0, "connectionstyle": "arc3,rad=-0.15"},
    )
    ax_ola.annotate(
        "Corte 2035: 11,356 t\n(~103 mil baterías · 1,576 MWh)",
        xy=(2035, y_35),
        xytext=(2027.8, 32500),
        fontsize=8.6,
        fontweight="bold",
        color=GUINDA,
        bbox={"boxstyle": "round,pad=0.4", "fc": PANEL, "ec": GUINDA, "alpha": 0.97},
        arrowprops={"arrowstyle": "->", "color": GUINDA, "lw": 1.2, "connectionstyle": "arc3,rad=-0.15"},
    )

    ax_ola.text(2040.25, alto_tot["toneladas_p50"].iloc[-1] + 900, "Alto: 43.8k t", fontsize=8.3, color=GUINDA, fontweight="bold")
    ax_ola.text(2040.25, base_tot["toneladas_p50"].iloc[-1] - 400, "Base: 38.7k t", fontsize=8.5, color=TEXTO, fontweight="bold")
    ax_ola.text(2040.25, bajo_tot["toneladas_p50"].iloc[-1] - 1200, "Bajo: 30.7k t", fontsize=8.3, color=TEAL, fontweight="bold")

    ax_ola.set_xlim(2024, 2043.1)
    ax_ola.set_ylim(0, 76000)
    ax_ola.set_xticks(range(2024, 2041, 2))
    ax_ola.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v/1000:.0f}k"))
    ax_ola.set_ylabel("Toneladas retiradas por año", fontsize=9.1)
    ax_ola.set_title("Flujo anual de baterías retiradas (2024–2040)", loc="left", fontsize=11.0, fontweight="bold", pad=10, color=TEXTO)
    ax_ola.legend(frameon=False, fontsize=8.1, loc="upper left", ncol=2, labelcolor=TEXTO2)

    # Panel derecho superior: capacidad autorizada (escala log10)
    ax_cap = fig.add_subplot(gs_main[0, 1])
    estilizar_eje(ax_cap, "x")
    etiquetas_cap = [
        "Reciclaje RP total\n(Rubro 1, 181 perm.)",
        "Reciclaje baterías\nplomo-ácido",
        "Bajas proyectadas\nVE/híbridos (2035)",
        "Reciclaje autorizado\nbaterías de litio",
    ]
    valores_cap = [
        brecha_res["reciclaje_rp_total_t_anio"],
        brecha_res["reciclaje_plomo_t_anio"],
        11356.2,
        0.0,
    ]
    colores_cap = [PIZARRA, OCRE, AZUL, TERRACOTA]
    y_pos = np.arange(len(etiquetas_cap))
    vals_plot = [np.log10(v + 1) if v > 0 else 0.14 for v in valores_cap]
    ax_cap.barh(y_pos, vals_plot, height=0.55, color=colores_cap, alpha=0.90, edgecolor="none")

    textos_cap = [
        "7.05 M t/año",
        "2.02 M t/año",
        "11,356 t/año",
        "0 t/año (déficit total)",
    ]
    for i, (vp, txt) in enumerate(zip(vals_plot, textos_cap)):
        ax_cap.text(
            vp + 0.18,
            i,
            txt,
            va="center",
            fontsize=8.5,
            fontweight="bold" if i >= 2 else "normal",
            color=TERRACOTA if i == 3 else TEXTO,
        )

    ax_cap.set_yticks(y_pos, etiquetas_cap)
    ax_cap.invert_yaxis()
    ax_cap.set_xlim(0, 9.6)
    ax_cap.set_xticks([0, 2, 4, 6, 7])
    ax_cap.set_xticklabels(["0", "10²", "10⁴", "10⁶", "10⁷"])
    ax_cap.set_xlabel("Capacidad o flujo (t/año, escala log₁₀)", fontsize=8.4)
    ax_cap.set_title("Asimetría de capacidad autorizada (SEMARNAT)", loc="left", fontsize=10.8, fontweight="bold", pad=10, color=TEXTO)

    # Panel derecho inferior: distribución de destino 2035
    ax_don = fig.add_subplot(gs_main[1, 1])
    ax_don.set_facecolor(PANEL)
    for lado in ("top", "right", "left", "bottom"):
        ax_don.spines[lado].set_color(BORDE)
        ax_don.spines[lado].set_linewidth(0.95)
    ax_don.set_xticks([])
    ax_don.set_yticks([])

    soh_80 = float(dest_35["toneladas_sale_por_vehiculo_soh_mayor_80"].sum())
    sv_80_70 = float(dest_35["toneladas_segunda_vida_80_70"].sum())
    rec_dir = float(dest_35["toneladas_reciclaje_directo"].sum())
    tot_35 = soh_80 + sv_80_70 + rec_dir

    tamanos = [soh_80, sv_80_70, rec_dir]
    colores_d = [AZUL, TEAL, TERRACOTA]
    ax_don.pie(
        tamanos,
        radius=0.86,
        center=(-0.62, -0.02),
        colors=colores_d,
        startangle=100,
        counterclock=False,
        wedgeprops={"width": 0.30, "edgecolor": PANEL, "linewidth": 2.2},
    )
    ax_don.text(-0.62, 0.05, "11,356 t", ha="center", va="center", fontsize=12.2, fontweight="bold", color=TEXTO)
    ax_don.text(-0.62, -0.14, "corte 2035", ha="center", va="center", fontsize=8.4, color=TEXTO2)

    leyenda_items = [
        (AZUL, "SoH > 80% (fin del vehículo)", f"{soh_80:,.0f} t  ({100*soh_80/tot_35:.1f}%)"),
        (TEAL, "Segunda vida (SoH 80–70%)", f"{sv_80_70:,.0f} t  ({100*sv_80_70/tot_35:.1f}%)"),
        (TERRACOTA, "Reciclaje directo (HEV)", f"{rec_dir:,.0f} t  ({100*rec_dir/tot_35:.1f}%)"),
    ]
    for idx, (col, lbl, val) in enumerate(leyenda_items):
        yy = 0.42 - idx * 0.40
        ax_don.add_patch(mpatches.Rectangle((0.36, yy - 0.07), 0.085, 0.14, facecolor=col, edgecolor="none"))
        ax_don.text(0.51, yy + 0.05, lbl, fontsize=8.5, fontweight="bold", color=TEXTO, va="center")
        ax_don.text(0.51, yy - 0.10, val, fontsize=8.4, color=col, va="center", fontweight="bold")

    ax_don.set_xlim(-1.62, 1.98)
    ax_don.set_ylim(-1.02, 1.02)
    ax_don.set_aspect("equal")
    ax_don.set_title("Clasificación de destino de las baterías retiradas en 2035", loc="left", fontsize=10.8, fontweight="bold", pad=10, color=TEXTO)

    fig.savefig(salida / "01_hero_panorama_mx.png", dpi=240, facecolor=BG)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Figura 2: Distribución geográfica de retiros 2035 + física de Arrhenius
# ---------------------------------------------------------------------------
def fig_02_mapa_clima(salida: Path) -> None:
    cfg = yaml.safe_load((RAIZ / "modelos/config_fase3.yaml").read_text(encoding="utf-8"))
    mapeo = cfg["vida_flota"]["mapeo_capital_entidad"]
    pts = pd.read_csv(RAIZ / "config/puntos_interes.csv")
    rc = pd.read_csv(RAIZ / "resultados/fase7/retiros_por_clima.csv").dropna(subset=["temp_media_c"])

    caps = pts[pts["id"].str.startswith("cap_")].copy()
    caps["entidad"] = caps["id"].map(mapeo)
    df = caps.merge(rc, on="entidad", how="inner")
    minas = pts[pts["id"].str.startswith("mina_")].copy()

    fig = plt.figure(figsize=(15.8, 7.3), facecolor=BG)
    encabezado_figura(
        fig,
        "Distribución geográfica y clima · 32 entidades y 3 zonas mineras",
        "Concentración territorial de retiros en 2035 y efecto térmico sobre la vida útil",
        "Tamaño: toneladas retiradas en 2035 (base P50) · Color: vida mediana de la batería BEV bajo cinética de Arrhenius",
        "Fuentes: INEGI RAIAVL, NASA POWER (2016–2025), Wikidata/DOF (coordenadas), Landsat 8/9 (NDVI) · Simulación de 20,000 vehículos/estado",
    )

    gs = gridspec.GridSpec(1, 2, left=0.055, right=0.965, top=0.832, bottom=0.115, width_ratios=[1.22, 1.0], wspace=0.22)

    # Panel izquierdo: mapa de las 32 capitales y 3 zonas mineras
    ax_m = fig.add_subplot(gs[0, 0])
    estilizar_eje(ax_m, "both")

    cmap = plt.cm.RdYlBu
    norm = plt.Normalize(vmin=8.8, vmax=20.8)
    s_vals = 44 + 780 * (df["toneladas_2035"] / df["toneladas_2035"].max()) ** 0.72

    top4 = df.nlargest(4, "toneladas_2035")
    s_top4 = 44 + 780 * (top4["toneladas_2035"] / df["toneladas_2035"].max()) ** 0.72
    ax_m.scatter(
        top4["longitud"],
        top4["latitud"],
        s=s_top4 * 1.9,
        color=GUINDA,
        alpha=0.10,
        edgecolors=GUINDA,
        linewidths=0.9,
        zorder=2,
    )

    sc = ax_m.scatter(
        df["longitud"],
        df["latitud"],
        s=s_vals,
        c=df["mediana_bateria_sola_anios"],
        cmap=cmap,
        norm=norm,
        alpha=0.93,
        edgecolors=TEXTO,
        linewidths=0.75,
        zorder=4,
    )

    ax_m.scatter(
        minas["longitud"],
        minas["latitud"],
        marker="D",
        s=62,
        facecolor=PANEL,
        edgecolor=TEXTO,
        linewidth=1.6,
        zorder=6,
    )

    anot_estados = {
        "Ciudad de México": ("CDMX\n3,131 t · 20.1 a", (-1.8, -3.7), "center"),
        "México": ("Edomex\n1,114 t", (-8.8, -3.2), "right"),
        "Jalisco": ("Jalisco\n1,102 t · 13.6 a", (-4.8, -0.4), "right"),
        "Nuevo León": ("Nuevo León\n1,031 t · 15.5 a", (3.2, 3.0), "left"),
        "Sinaloa": ("Sinaloa\n584 t · 9.8 a", (-4.3, -1.3), "right"),
        "Yucatán": ("Yucatán\n435 t · 9.1 a", (0.8, 4.3), "center"),
        "Baja California": ("B.C.\n320 t · 10.0 a", (1.2, -2.3), "left"),
        "Campeche": ("Campeche\n9.0 a", (-0.6, -3.7), "center"),
    }
    for ent, (txt, (dx, dy), ha) in anot_estados.items():
        fila = df[df["entidad"] == ent].iloc[0]
        ax_m.annotate(
            txt,
            xy=(fila["longitud"], fila["latitud"]),
            xytext=(fila["longitud"] + dx, fila["latitud"] + dy),
            ha=ha,
            va="center",
            fontsize=7.7,
            fontweight="bold" if ent in ("Ciudad de México", "Nuevo León", "Jalisco", "México") else "normal",
            color=TEXTO,
            bbox={"boxstyle": "round,pad=0.22", "fc": PANEL, "ec": BORDE, "alpha": 0.94},
            arrowprops={"arrowstyle": "-", "color": PIZARRA, "lw": 0.85, "alpha": 0.85},
            zorder=7,
        )

    anot_minas = {
        "mina_cu_cananea": ("Cananea (Cu)\nNDVI −22.9% (p<0.001)", (4.2, 1.3), "left"),
        "mina_li_bacadehuachi": ("Bacadéhuachi (Li)\nNDVI −2.0% (n.s.)", (4.2, -1.3), "left"),
        "mina_mn_molango": ("Molango (Mn)\nNDVI −2.1% (n.s.)", (2.4, 3.2), "left"),
    }
    for mid, (txt, (dx, dy), ha) in anot_minas.items():
        fila = minas[minas["id"] == mid].iloc[0]
        ax_m.annotate(
            txt,
            xy=(fila["longitud"], fila["latitud"]),
            xytext=(fila["longitud"] + dx, fila["latitud"] + dy),
            ha=ha,
            va="center",
            fontsize=7.3,
            color=TERRACOTA if "cananea" in mid else TEXTO2,
            fontweight="bold" if "cananea" in mid else "normal",
            arrowprops={"arrowstyle": "->", "color": TERRACOTA if "cananea" in mid else PIZARRA, "lw": 0.85},
            zorder=7,
        )

    ax_m.set_xlim(-117.8, -85.5)
    ax_m.set_ylim(14.0, 34.2)
    ax_m.set_aspect(1.0 / np.cos(np.radians(23.5)))
    ax_m.set_xlabel("Longitud (°O)", fontsize=8.8)
    ax_m.set_ylabel("Latitud (°N)", fontsize=8.8)
    ax_m.set_title("Distribución espacial: retiros 2035, vida útil y zonas mineras (rombos)", loc="left", fontsize=10.6, fontweight="bold", pad=10, color=TEXTO)

    cbar = fig.colorbar(sc, ax=ax_m, orientation="horizontal", fraction=0.045, pad=0.14, aspect=32)
    cbar.set_label("Vida mediana de la batería BEV hasta 80% SoH (años)", fontsize=8.2, color=TEXTO2)
    cbar.ax.tick_params(colors=TEXTO2, labelsize=8)
    cbar.outline.set_edgecolor(BORDE)

    # Panel derecho: curva física Arrhenius
    ax_a = fig.add_subplot(gs[0, 1])
    estilizar_eje(ax_a, "both")

    ax_a.axvspan(24.0, 28.4, color=TERRACOTA, alpha=0.07, zorder=1)
    ax_a.axvline(24.0, color=TERRACOTA, lw=1.15, ls="--", alpha=0.75, zorder=2)

    t_grid = np.linspace(13.8, 28.0, 200)
    r_gas = 8.314462618
    ea = 50000.0
    af_grid = np.exp((ea / r_gas) * (1.0 / 298.15 - 1.0 / (t_grid + 273.15)))
    orden_t = df.sort_values("temp_media_c")
    vida_ref_25 = float(np.interp(25.0, orden_t["temp_media_c"], orden_t["mediana_bateria_sola_anios"]))
    ax_a.plot(t_grid, vida_ref_25 / af_grid, color=TEXTO2, lw=1.7, ls="--", alpha=0.80, label="Curva teórica Arrhenius (Ea = 50 kJ/mol)", zorder=3)

    m_cal = float(df[df["temp_media_c"] >= 24.0]["mediana_bateria_sola_anios"].mean())
    m_tem = float(df[df["temp_media_c"] < 24.0]["mediana_bateria_sola_anios"].mean())
    ax_a.hlines(m_tem, 13.8, 23.9, color=AZUL, lw=1.5, ls=":", alpha=0.9, zorder=3)
    ax_a.hlines(m_cal, 24.1, 28.3, color=TERRACOTA, lw=1.5, ls=":", alpha=0.9, zorder=3)

    ax_a.scatter(
        df["temp_media_c"],
        df["mediana_bateria_sola_anios"],
        s=36 + 340 * (df["toneladas_2035"] / df["toneladas_2035"].max()) ** 0.72,
        c=df["mediana_bateria_sola_anios"],
        cmap=cmap,
        norm=norm,
        alpha=0.94,
        edgecolors=TEXTO,
        linewidths=0.75,
        zorder=5,
    )

    etq_a = [
        ("Tlaxcala", (0.75, 0.72), "left"),
        ("Ciudad de México", (-0.50, -1.05), "center"),
        ("Nuevo León", (1.25, 0.85), "left"),
        ("Jalisco", (0.75, 0.55), "left"),
        ("Sonora", (-1.15, 0.95), "right"),
        ("Sinaloa", (0.45, 0.95), "left"),
        ("Campeche", (-0.65, -0.95), "right"),
    ]
    for ent, (dx, dy), ha in etq_a:
        fila = df[df["entidad"] == ent].iloc[0]
        ax_a.annotate(
            CORTOS.get(ent, ent),
            xy=(fila["temp_media_c"], fila["mediana_bateria_sola_anios"]),
            xytext=(fila["temp_media_c"] + dx, fila["mediana_bateria_sola_anios"] + dy),
            fontsize=8.0,
            color=TEXTO,
            ha=ha,
            va="center",
            arrowprops={"arrowstyle": "-", "color": PIZARRA, "lw": 0.75},
            zorder=6,
        )

    ax_a.text(
        14.1,
        14.4,
        f"23 entidades < 24 °C\nmedia: {m_tem:.1f} años",
        fontsize=8.3,
        color=AZUL,
        fontweight="bold",
        bbox={"boxstyle": "round,pad=0.3", "fc": PANEL, "ec": AZUL, "alpha": 0.95},
    )
    ax_a.text(
        24.22,
        m_cal + 2.8,
        f"9 entidades ≥ 24 °C\nmedia: {m_cal:.1f} años\n(−38% frente al resto)",
        fontsize=8.2,
        color=TERRACOTA,
        fontweight="bold",
        bbox={"boxstyle": "round,pad=0.3", "fc": PANEL, "ec": TERRACOTA, "alpha": 0.95},
    )

    ax_a.text(
        0.04,
        0.06,
        "Desigualdad de Jensen (convexo para Ea/RT > 2):\nE[AF(T)] ≥ AF(E[T]): se promedia AF mes a mes,\nno la temperatura media anual.",
        transform=ax_a.transAxes,
        fontsize=7.8,
        color=TEXTO2,
        bbox={"boxstyle": "round,pad=0.4", "fc": BG, "ec": BORDE, "alpha": 0.96},
    )

    ax_a.set_xlim(13.6, 28.4)
    ax_a.set_ylim(7.2, 22.0)
    ax_a.set_xlabel("Temperatura media anual de la capital (°C, NASA POWER)", fontsize=8.8)
    ax_a.set_ylabel("Vida mediana de la batería BEV sola (años)", fontsize=8.8)
    ax_a.set_title("Efecto de la temperatura ambiental (ley de Arrhenius)", loc="left", fontsize=10.6, fontweight="bold", pad=10, color=TEXTO)
    ax_a.legend(frameon=False, fontsize=8.1, loc="upper right", labelcolor=TEXTO2)

    fig.savefig(salida / "02_mapa_clima_retiros_mx.png", dpi=240, facecolor=BG)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Figura 3: Segunda vida, reciclaje retrasado, margen por celda y umbral 80 vs 70
# ---------------------------------------------------------------------------
def fig_03_segunda_vida(salida: Path) -> None:
    rr = pd.read_csv(RAIZ / "resultados/segunda_vida/reciclaje_retrasado_resumen.csv")
    rr = rr[rr["anio"] >= 2025].copy()
    cel = pd.read_csv(RAIZ / "resultados/segunda_vida/celdas_80_70.csv")
    s70 = pd.read_csv(RAIZ / "resultados/sensibilidad_umbral_70/retiros_umbral_80_vs_70.csv")

    fig = plt.figure(figsize=(15.8, 7.5), facecolor=BG)
    encabezado_figura(
        fig,
        "Segunda vida y sensibilidad · Línea 2",
        "Impacto de la segunda vida y del umbral de retiro sobre la demanda de reciclaje",
        "Reutilizar paquetes entre 80% y 70% de SoH pospone entre 3 y 7 años la llegada de baterías a plantas de reciclaje",
        "Fuentes: celdas CALCE, NASA y Oxford (margen 80→70% SoH), modelo de flota nacional y sensibilidad de umbral de retiro (semilla 42)",
    )

    gs = gridspec.GridSpec(
        2,
        2,
        left=0.06,
        right=0.965,
        top=0.832,
        bottom=0.105,
        width_ratios=[1.25, 1.0],
        height_ratios=[1.15, 0.95],
        wspace=0.25,
        hspace=0.45,
    )

    # Panel izquierdo: reciclaje retrasado 2025-2040
    ax_r = fig.add_subplot(gs[:, 0])
    estilizar_eje(ax_r, "y")

    x = rr["anio"].to_numpy()
    y0 = rr["reciclaje_adopcion_0"].to_numpy()
    y50 = rr["reciclaje_adopcion_0.5"].to_numpy()
    y100 = rr["reciclaje_adopcion_1"].to_numpy()

    ax_r.fill_between(x, y100, y0, color=TEAL, alpha=0.11, label="Toneladas diferidas por segunda vida (3–7 años)")
    ax_r.fill_between(x, y50, y0, color=OCRE, alpha=0.07)

    for vals, col, ls, lbl in [
        (y0, TERRACOTA, "-", "0% adopción (situación actual sin norma ni mercado)"),
        (y50, OCRE, "--", "50% adopción (escenario intermedio)"),
        (y100, TEAL, "-", "100% adopción (potencial máximo regulado)"),
    ]:
        ax_r.plot(x, vals, color=col, lw=2.3, ls=ls, label=lbl, zorder=4)

    r35 = rr[rr["anio"] == 2035].iloc[0]
    v0_35, v50_35, v100_35 = float(r35["reciclaje_adopcion_0"]), float(r35["reciclaje_adopcion_0.5"]), float(r35["reciclaje_adopcion_1"])
    ax_r.scatter([2035, 2035, 2035], [v0_35, v50_35, v100_35], s=46, color=[TERRACOTA, OCRE, TEAL], edgecolor=PANEL, lw=1.1, zorder=6)
    ax_r.annotate(
        "",
        xy=(2035, v100_35 + 350),
        xytext=(2035, v0_35 - 350),
        arrowprops={"arrowstyle": "<->", "color": TEAL, "lw": 1.6},
    )
    ax_r.annotate(
        "Corte 2035: −71.5%\n11,356 t → 3,232 t\n(28,538 t diferidas\nen 2026–2035)",
        xy=(2035, (v0_35 + v100_35) / 2.0),
        xytext=(2032.1, 21500),
        ha="center",
        va="center",
        fontsize=8.4,
        fontweight="bold",
        color=TEAL,
        bbox={"boxstyle": "round,pad=0.4", "fc": PANEL, "ec": TEAL, "alpha": 0.97},
        arrowprops={"arrowstyle": "->", "color": TEAL, "lw": 1.2, "connectionstyle": "arc3,rad=0.18"},
        zorder=7,
    )

    ax_r.text(2040.25, y0[-1], f"{y0[-1]/1000:.1f}k t", va="center", fontsize=8.5, fontweight="bold", color=TERRACOTA)
    ax_r.text(2040.25, y50[-1], f"{y50[-1]/1000:.1f}k t", va="center", fontsize=8.5, fontweight="bold", color=OCRE)
    ax_r.text(2040.25, y100[-1], f"{y100[-1]/1000:.1f}k t", va="center", fontsize=8.5, fontweight="bold", color=TEAL)

    ax_r.set_xlim(2025, 2042.1)
    ax_r.set_ylim(0, 42500)
    ax_r.set_xticks(range(2025, 2041, 3))
    ax_r.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v/1000:.0f}k"))
    ax_r.set_ylabel("Toneladas que llegan a reciclaje por año", fontsize=9.0)
    ax_r.set_title("Demanda anual de reciclaje según adopción de segunda vida", loc="left", fontsize=10.8, fontweight="bold", pad=10, color=TEXTO)
    ax_r.legend(frameon=False, fontsize=8.1, loc="upper left", labelcolor=TEXTO2)

    # Panel derecho superior: margen 80->70% por celda
    ax_c = fig.add_subplot(gs[0, 1])
    estilizar_eje(ax_c, "x")
    cel_ord = cel.sort_values(["conjunto", "margen"], ascending=[True, True]).reset_index(drop=True)
    col_conj = {"calce": AZUL, "nasa_pcoe": OCRE, "oxford": CIRUELA}
    nom_conj = {"calce": "CALCE", "nasa_pcoe": "NASA", "oxford": "Oxford"}

    y_c = np.arange(len(cel_ord))
    ax_c.axvline(20.0, color=TEAL, lw=1.35, ls="--", zorder=2)
    ax_c.axvline(30.0, color=PIZARRA, lw=1.1, ls=":", zorder=2)
    for i, fila in cel_ord.iterrows():
        col = col_conj[fila["conjunto"]]
        pct = 100.0 * float(fila["margen"])
        ax_c.hlines(i, 0, pct, color=col, lw=1.8, alpha=0.78, zorder=3)
        es_ind = fila["clase"] == "indeterminada"
        ax_c.scatter(
            pct,
            i,
            s=44,
            facecolor=PANEL if es_ind else col,
            edgecolor=col,
            linewidth=1.7,
            zorder=5,
        )

    ax_c.text(19.2, 13.85, "Base 20%", fontsize=7.6, color=TEAL, fontweight="bold", ha="right", va="bottom")
    ax_c.text(31.0, 13.85, "Sens. 30%", fontsize=7.5, color=PIZARRA, fontweight="bold", ha="left", va="bottom")
    ax_c.text(
        45.5,
        2.3,
        "Umbral 20%: p_apta = 1.00\n  (12 aptas · 0 no aptas · 2 indet.)\nUmbral 30%: p_apta = 0.55\n  (IC 90%: 0.40–0.70)",
        fontsize=7.5,
        color=TEXTO2,
        va="center",
        bbox={"boxstyle": "round,pad=0.38", "fc": BG, "ec": BORDE, "alpha": 0.96},
    )
    etq_c = [f"{nom_conj[r.conjunto]} · {r.celda}" + (" *" if r.clase == "indeterminada" else "") for r in cel_ord.itertuples()]
    ax_c.set_yticks(y_c, etq_c)
    ax_c.tick_params(axis="y", labelsize=7.4)
    ax_c.set_xlim(0, 84)
    ax_c.set_ylim(-0.8, 15.1)
    ax_c.set_xlabel("Margen adicional m = (t₇₀ − t₈₀) / t₈₀ (%)  [* = censurada antes de 70%]", fontsize=8.0)
    ax_c.set_title("Evidencia en laboratorio: margen entre 80% y 70% de SoH", loc="left", fontsize=10.3, fontweight="bold", pad=8, color=TEXTO)

    # Panel derecho inferior: sensibilidad al umbral 80% vs 70%
    ax_u = fig.add_subplot(gs[1, 1])
    estilizar_eje(ax_u, "y")
    sub70 = (
        s70[s70["anio"].isin([2030, 2035, 2040])]
        .groupby(["umbral_retiro_soh", "anio"])["toneladas_p50"]
        .sum()
        .unstack(0)
    )
    anios_u = [2030, 2035, 2040]
    xu = np.arange(len(anios_u))
    w = 0.34
    v80 = [float(sub70.loc[a, 0.8]) for a in anios_u]
    v70 = [float(sub70.loc[a, 0.7]) for a in anios_u]

    ax_u.bar(xu - w / 2, v80, width=w, color=AZUL, alpha=0.90, label="Retiro al 80% SoH (base)")
    ax_u.bar(xu + w / 2, v70, width=w, color=TEAL, alpha=0.90, label="Retiro al 70% SoH (garantías)")

    for i, (a80, a70) in enumerate(zip(v80, v70)):
        diff_pct = 100.0 * (a70 - a80) / a80
        ax_u.text(i - w / 2, a80 + 900, f"{a80/1000:.1f}k", ha="center", fontsize=8.1, color=AZUL, fontweight="bold")
        ax_u.text(
            i + w / 2,
            a70 + 900,
            f"{a70/1000:.1f}k\n({diff_pct:.0f}%)",
            ha="center",
            fontsize=7.8,
            color=TEAL,
            fontweight="bold",
        )

    ax_u.set_xticks(xu, [str(a) for a in anios_u])
    ax_u.set_ylim(0, 48500)
    ax_u.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v/1000:.0f}k"))
    ax_u.set_ylabel("Toneladas/año", fontsize=8.5)
    ax_u.set_title("Sensibilidad al umbral de retiro (80% frente a 70% SoH)", loc="left", fontsize=10.3, fontweight="bold", pad=8, color=TEXTO)
    ax_u.legend(frameon=False, fontsize=7.9, loc="upper left", labelcolor=TEXTO2)
    ax_u.text(
        0.025,
        0.46,
        "Aun al 70% (9,499 t en 2035),\ncon 0 t/año autorizadas\nel déficit permanece en 100%.",
        transform=ax_u.transAxes,
        fontsize=7.6,
        color=TERRACOTA,
        bbox={"boxstyle": "round,pad=0.32", "fc": PANEL, "ec": TERRACOTA, "alpha": 0.96},
    )

    fig.savefig(salida / "03_segunda_vida_y_retraso.png", dpi=240, facecolor=BG)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Figura 4: Validación fuera de muestra (ventas MASE + SoH transferencia 43 C)
# ---------------------------------------------------------------------------
def fig_04_duelo_modelos(salida: Path) -> None:
    val = pd.read_csv(RAIZ / "resultados/fase3/ventas_validacion_corto_plazo.csv")
    soh_val = pd.read_csv(RAIZ / "resultados/fase5/soh_validacion.csv")
    soh_tr = pd.read_csv(RAIZ / "resultados/fase5/soh_transferencia.csv")

    fig = plt.figure(figsize=(15.8, 7.0), facecolor=BG)
    encabezado_figura(
        fig,
        "Validación fuera de muestra · Fases 4 y 5",
        "Comparación de modelos: pronóstico de ventas a 12 meses y predicción de SoH",
        "Con ~130 meses de historia SARIMA supera a LSTM; fuera de la temperatura de entrenamiento la extrapolación lineal supera al MLP",
        "Fuentes: INEGI RAIAVL (24 orígenes móviles, 222 pronósticos por modelo/tipo), CALCE, NASA PCoE (24 °C y 43 °C) y Oxford",
    )

    gs = gridspec.GridSpec(1, 2, left=0.095, right=0.965, top=0.822, bottom=0.128, width_ratios=[1.12, 1.0], wspace=0.26)

    # Panel izquierdo: MASE 6 modelos
    ax_m = fig.add_subplot(gs[0, 0])
    estilizar_eje(ax_m, "x")
    orden = ["sarima", "lightgbm", "ets", "deriva_estacional", "naive_estacional", "lstm"]
    nombres = {
        "sarima": "SARIMA",
        "lightgbm": "LightGBM directo",
        "ets": "ETS amortiguado",
        "deriva_estacional": "Deriva estacional",
        "naive_estacional": "Naive estacional",
        "lstm": "LSTM (PyTorch)",
    }
    y = np.arange(len(orden))
    offsets = {"BEV": -0.25, "PHEV": 0.0, "HEV": 0.25}
    colores_t = {"BEV": AZUL, "PHEV": OCRE, "HEV": TEAL}
    ganadores = {("BEV", "sarima"), ("HEV", "sarima"), ("PHEV", "lightgbm")}

    ax_m.axvline(1.0, color=TERRACOTA, lw=1.25, ls="--", alpha=0.8, zorder=2)
    ax_m.text(1.02, 0.04, "MASE = 1.0\n(referencia naive)", fontsize=7.8, color=TERRACOTA, va="top")

    for tipo in ("BEV", "PHEV", "HEV"):
        sub = val[val["tipo"] == tipo].set_index("modelo").loc[orden]
        pos = y + offsets[tipo]
        ax_m.barh(pos, sub["MASE"], height=0.22, color=colores_t[tipo], alpha=0.88, label=tipo, zorder=3)
        for yi, (mod, mase_val) in zip(pos, sub["MASE"].items()):
            es_gan = (tipo, mod) in ganadores
            suf = " (mín.)" if es_gan else ""
            en_borde = es_gan and mase_val > 0.80
            ax_m.text(
                mase_val - 0.03 if en_borde else mase_val + 0.022,
                yi,
                f"{mase_val:.2f}{suf}",
                va="center",
                ha="right" if en_borde else "left",
                fontsize=7.6,
                fontweight="bold" if es_gan else "normal",
                color="#FFFFFF" if en_borde else (TEXTO if es_gan else TEXTO2),
            )

    ax_m.set_yticks(y, [nombres[m] for m in orden])
    ax_m.invert_yaxis()
    ax_m.set_xlim(0, 1.90)
    ax_m.set_xlabel("MASE en escala logarítmica (menor es mejor · horizonte 12 meses)", fontsize=8.8)
    ax_m.set_title("Validación de origen móvil en series de ventas (6 modelos)", loc="left", fontsize=10.8, fontweight="bold", pad=10, color=TEXTO)
    ax_m.legend(frameon=False, fontsize=8.3, loc="lower right", labelcolor=TEXTO2)

    # Panel derecho: SoH dentro de dominio vs transferencia térmica 24 -> 43 C
    ax_s = fig.add_subplot(gs[0, 1])
    estilizar_eje(ax_s, "y")

    prom = soh_val.groupby(["conjunto", "modelo"])["rmse_soh_pp"].mean().unstack("modelo")
    tr = soh_tr.set_index("modelo")["rmse_soh_pp"]

    grupos = ["CALCE\n25 °C\n(h=50)", "NASA\n24 °C\n(h=5)", "Oxford\n40 °C\n(h=500)", "Transferencia\n24 °C → 43 °C\n(fuera de rango)"]
    pers = [prom.loc["calce", "persistencia"], prom.loc["nasa_pcoe", "persistencia"], prom.loc["oxford", "persistencia"], tr["persistencia"]]
    lin = [prom.loc["calce", "lineal"], prom.loc["nasa_pcoe", "lineal"], prom.loc["oxford", "lineal"], tr["lineal"]]
    mlp = [prom.loc["calce", "mlp_ensamble"], prom.loc["nasa_pcoe", "mlp_ensamble"], prom.loc["oxford", "mlp_ensamble"], tr["mlp_ensamble"]]

    ax_s.axvspan(2.52, 3.48, color=TERRACOTA, alpha=0.07, zorder=1)
    ax_s.axvline(2.52, color=TERRACOTA, lw=1.15, ls="--", alpha=0.75, zorder=2)

    xs = np.arange(len(grupos))
    w = 0.25
    ax_s.bar(xs - w, pers, width=w, color=PIZARRA, alpha=0.78, label="Persistencia (ŷ = 0)", zorder=3)
    ax_s.bar(xs, lin, width=w, color=OCRE, alpha=0.90, label="Extrapolación lineal", zorder=3)
    ax_s.bar(xs + w, mlp, width=w, color=AZUL, alpha=0.92, label="MLP ensamble (5 redes NumPy)", zorder=3)

    for i in range(len(grupos)):
        for dx, v, col in [(-w, pers[i], PIZARRA), (0, lin[i], OCRE), (w, mlp[i], AZUL)]:
            ax_s.text(i + dx, v + 0.12, f"{v:.2f}", ha="center", va="bottom", fontsize=7.6, color=col, fontweight="bold")

    ax_s.annotate(
        "Transferencia térmica (24 → 43 °C):\nla extrapolación lineal (0.66 pp)\nsupera al ensamble MLP (1.16 pp)",
        xy=(3.0, 0.98),
        xytext=(0.82, 4.15),
        fontsize=8.0,
        fontweight="bold",
        color=TERRACOTA,
        bbox={"boxstyle": "round,pad=0.38", "fc": PANEL, "ec": TERRACOTA, "alpha": 0.98},
        arrowprops={"arrowstyle": "->", "color": TERRACOTA, "lw": 1.2, "connectionstyle": "arc3,rad=-0.16"},
        zorder=6,
    )

    ax_s.text(0.45, 5.60, "Dentro del dominio:\nmenor error con MLP (3/3)", ha="left", va="center", fontsize=8.0, color=AZUL, fontweight="bold")
    ax_s.set_xticks(xs, grupos)
    ax_s.set_ylim(0, 6.55)
    ax_s.set_ylabel("RMSE de SoH (puntos porcentuales · menor es mejor)", fontsize=8.8)
    ax_s.set_title("Predicción de SoH: validación por celda frente a cambio térmico", loc="left", fontsize=10.8, fontweight="bold", pad=10, color=TEXTO)
    ax_s.legend(frameon=False, fontsize=8.0, loc="upper right", labelcolor=TEXTO2)

    fig.savefig(salida / "04_duelo_modelos_y_soh.png", dpi=240, facecolor=BG)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Figura 5: Ciclo de vida CO2e/km + Índices de Sobol
# ---------------------------------------------------------------------------
def fig_05_carbono_sobol(salida: Path) -> None:
    esc = pd.read_csv(RAIZ / "resultados/fase6/escenarios_red.csv")
    rep = pd.read_csv(RAIZ / "resultados/fase7/reparto_emisiones.csv")
    sobol = pd.read_csv(RAIZ / "resultados/fase6/sobol_indices.csv").sort_values("ST", ascending=True).tail(9)

    fig = plt.figure(figsize=(15.8, 7.1), facecolor=BG)
    encabezado_figura(
        fig,
        "Análisis de ciclo de vida y sensibilidad · Fase 6 · Monte Carlo y Sobol",
        "Emisiones de ciclo de vida por escenario de red e índices globales de Sobol",
        "Izquierda: 20,000 corridas Monte Carlo por escenario de red (SEN) · Derecha: índices de Sobol (Saltelli/Jansen, 122,880 evaluaciones)",
        "Fuentes: CENACE (últimos 24 meses: 393–442 g CO₂e/kWh), GREET/Argonne, EPA, GLEC y simulación de flota nacional",
    )

    gs = gridspec.GridSpec(1, 2, left=0.055, right=0.965, top=0.822, bottom=0.132, width_ratios=[1.0, 1.08], wspace=0.46)

    # Panel izquierdo: CO2 por escenario de red (fabricación + uso)
    ax_c = fig.add_subplot(gs[0, 0])
    estilizar_eje(ax_c, "y")

    orden = [1, 0, 2, 3]
    e = esc.iloc[orden].reset_index(drop=True)
    fab_p50 = float(rep.loc[rep["etapa"].str.startswith("fabricación"), "g_km_p50"].iloc[0])
    gas_p50 = float(e["gas_p50"].iloc[0])

    xc = np.arange(len(e))
    uso_vals = np.maximum(0.0, e["bev_p50"].to_numpy() - fab_p50)
    ax_c.bar(xc, [fab_p50] * len(e), width=0.52, color=GUINDA, alpha=0.88, label=f"Fabricación (batería + auto: ~{fab_p50:.0f} g/km)", zorder=3)
    ax_c.bar(xc, uso_vals, bottom=[fab_p50] * len(e), width=0.52, color=AZUL, alpha=0.88, label="Uso eléctrico (red CENACE)", zorder=3)

    ax_c.errorbar(
        xc,
        e["bev_p50"],
        yerr=[e["bev_p50"] - e["bev_p5"], e["bev_p95"] - e["bev_p50"]],
        fmt="none",
        ecolor=TEXTO,
        elinewidth=1.35,
        capsize=4.5,
        label="Intervalo 90% (P5–P95)",
        zorder=5,
    )

    ax_c.axhline(gas_p50, color=TERRACOTA, lw=2.0, ls="--", zorder=4, label=f"Gasolina equivalente (P50: {gas_p50:.0f} g/km)")
    ax_c.axhspan(227, 350, color=TERRACOTA, alpha=0.055, zorder=1)

    for i, r in e.iterrows():
        y_etq = max(r["bev_p95"] + 7, gas_p50 + 8) if i == 0 else r["bev_p95"] + 7
        ax_c.text(
            i,
            y_etq,
            f"{r['bev_p50']:.0f} g\n(−{r['reduccion_p50']:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=8.5,
            fontweight="bold",
            color=TEAL,
            bbox={"boxstyle": "round,pad=0.16", "fc": PANEL, "ec": "none", "alpha": 0.90},
            zorder=6,
        )
        ax_c.text(
            i,
            fab_p50 * 0.45,
            f"eq.\n{r['equilibrio_km_p50']/1000:.1f}k km",
            ha="center",
            va="center",
            fontsize=7.4,
            color="#FFFFFF",
            fontweight="bold",
        )

    etq_red = [
        "Red fósil\n(479 g/kWh)",
        "Red actual\n(416 g/kWh)",
        "Red limpia\n(208 g/kWh)",
        "Muy limpia\n(117 g/kWh)",
    ]
    ax_c.set_xticks(xc, etq_red)
    ax_c.set_ylim(0, 365)
    ax_c.set_ylabel("g CO₂e por km recorrido (mina a fin de uso)", fontsize=8.8)
    ax_c.set_title("Ciclo de vida por escenario de red eléctrica", loc="left", fontsize=10.8, fontweight="bold", pad=10, color=TEXTO)
    ax_c.legend(frameon=False, fontsize=7.8, loc="upper right", labelcolor=TEXTO2)

    # Panel derecho: Sobol ST vs S1
    ax_s = fig.add_subplot(gs[0, 1])
    estilizar_eje(ax_s, "x")

    etiq_s = {
        "rendimiento_km_l": "Rendimiento del auto de gasolina",
        "u_vida_vehiculo": "Vida del vehículo (cuantil)",
        "u_vida_bateria": "Vida de la batería (flota)",
        "km_anio": "Kilómetros recorridos por año",
        "bateria_kwh": "Capacidad de batería (kWh)",
        "consumo_kwh_km": "Consumo del BEV (kWh/km)",
        "ef_bateria_kg_kwh": "Emisiones al fabricar la batería",
        "p_reemplazo_bateria": "Probabilidad de reemplazo",
        "u_red": "Intensidad de red (rango actual)",
    }

    ys = np.arange(len(sobol))
    ax_s.barh(ys, sobol["ST"], height=0.52, color=AZUL, alpha=0.84, label="Efecto total $S_T$ (incluye interacciones)", zorder=3)
    ax_s.errorbar(
        sobol["ST"],
        ys,
        xerr=[np.maximum(0, sobol["ST"] - sobol["ST_p5"]), np.maximum(0, sobol["ST_p95"] - sobol["ST"])],
        fmt="none",
        ecolor=TEXTO,
        elinewidth=1.15,
        capsize=3.0,
        zorder=4,
    )
    ax_s.scatter(
        sobol["S1"],
        ys,
        marker="D",
        s=42,
        color=OCRE,
        edgecolor=TEXTO,
        linewidth=0.8,
        label="Primer orden $S_1$ (efecto aislado)",
        zorder=5,
    )

    for yi, r in zip(ys, sobol.itertuples()):
        s1_limpio = 0.0 if abs(r.S1) < 0.005 else r.S1
        ax_s.text(
            max(r.ST_p95, r.ST, r.S1) + 0.018,
            yi,
            f"ST={r.ST:.3f} · S1={s1_limpio:.2f}",
            va="center",
            fontsize=7.6,
            color=TEXTO if r.ST > 0.08 else TEXTO2,
            fontweight="bold" if r.ST > 0.2 else "normal",
        )

    ax_s.set_yticks(ys, [etiq_s.get(e_id, e_id) for e_id in sobol["entrada"]])
    ax_s.set_xlim(-0.02, 0.78)
    ax_s.set_xlabel("Fracción de la varianza del ahorro (gasolina − BEV)", fontsize=8.8)
    ax_s.set_title("Sensibilidad global de Sobol (Σ S₁ = 0.91 · casi aditivo)", loc="left", fontsize=10.8, fontweight="bold", pad=10, color=TEXTO)
    ax_s.legend(frameon=False, fontsize=8.0, loc="lower right", labelcolor=TEXTO2)
    ax_s.text(
        0.40,
        0.19,
        "Nota sobre u_red (ST = 0.004):\nen Sobol varía solo en el rango\nactual (393–442 g/kWh). Entre\nescenarios mueve la reducción\nde 41% a 67%.",
        transform=ax_s.transAxes,
        fontsize=7.5,
        color=TEXTO2,
        bbox={"boxstyle": "round,pad=0.38", "fc": BG, "ec": BORDE, "alpha": 0.96},
    )

    fig.savefig(salida / "05_carbono_sobol_y_breakeven.png", dpi=240, facecolor=BG)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Figura 6: Weibull celda -> flota (adimensional t/eta + S(t) y h(t) por clima)
# ---------------------------------------------------------------------------
def fig_06_weibull_flota(salida: Path) -> None:
    eol = pd.read_csv(RAIZ / "resultados/fase3/eol_celdas.csv")
    par = pd.read_csv(RAIZ / "resultados/fase3/weibull_por_conjunto.csv").set_index("conjunto")
    com = json.loads((RAIZ / "resultados/fase3/weibull_beta_comun.json").read_text(encoding="utf-8"))
    flota = pd.read_csv(RAIZ / "resultados/fase3/vida_flota_entidad.csv")
    bev_f = flota[flota["tipo"] == "BEV"].set_index("entidad")

    fig = plt.figure(figsize=(15.8, 7.2), facecolor=BG)
    encabezado_figura(
        fig,
        "Supervivencia estadística · Fases 3 y 4 · Weibull con censura",
        "De celdas de laboratorio (β = 13.0) a flota nacional (β = 3.3–4.5)",
        "La dispersión del uso y del clima incrementa sd(ln T) y reduce el parámetro de forma conforme a β = π / (√6 · sd(ln T))",
        "Fuentes: CALCE (n=6), NASA PCoE (n=12, 8 cens.), Oxford (n=8, 4 cens.), prueba de Wilks (Λ=4.70, p=0.096) y simulación de flota",
    )

    gs = gridspec.GridSpec(
        2,
        2,
        left=0.06,
        right=0.965,
        top=0.825,
        bottom=0.112,
        width_ratios=[1.08, 1.05],
        height_ratios=[1.15, 0.92],
        wspace=0.22,
        hspace=0.36,
    )

    # Panel izquierdo: supervivencia adimensional S(t / eta)
    ax_w = fig.add_subplot(gs[:, 0])
    estilizar_eje(ax_w, "both")

    u = np.linspace(0.0, 1.75, 400)
    conj_estilo = [
        ("calce", "CALCE 25 °C (β = 13.04, η = 556)", AZUL),
        ("oxford", "Oxford 40 °C (β = 8.32, η = 7,463)", CIRUELA),
        ("nasa_pcoe", "NASA 24 °C (β = 4.51, η = 103)", OCRE),
    ]
    for cid, lbl, col in conj_estilo:
        beta_c, eta_c = float(par.loc[cid, "beta"]), float(par.loc[cid, "eta"])
        ax_w.plot(u, W.supervivencia(u, beta_c, 1.0), color=col, lw=2.3, label=lbl, zorder=4)
        g = eol[(eol["conjunto"] == cid) & eol["incluida"]]
        xk, yk, cens = kaplan_meier(g["tiempo"].to_numpy() / eta_c, g["evento"].astype(bool).to_numpy())
        ax_w.step(np.append(xk, 1.75), np.append(yk, yk[-1]), where="post", color=col, lw=1.1, ls=":", alpha=0.68, zorder=3)
        if len(cens) > 0:
            km_y = [yk[np.searchsorted(xk, v, side="right") - 1] for v in cens]
            ax_w.plot(cens, km_y, "|", color=col, ms=10, mew=2.0, zorder=5)

    beta_com = float(com["beta"])
    ax_w.plot(u, W.supervivencia(u, beta_com, 1.0), color=TEXTO, lw=1.6, ls="--", alpha=0.88, label=f"β común (Wilks): {beta_com:.2f}", zorder=4)
    beta_cdmx = float(bev_f.loc["Ciudad de México", "beta_flota"])
    ax_w.plot(u, W.supervivencia(u, beta_cdmx, 1.0), color=TERRACOTA, lw=2.2, ls="-.", label=f"Flota BEV CDMX (β = {beta_cdmx:.2f}, heterogénea)", zorder=4)

    e_inv = float(np.exp(-1.0))
    ax_w.axvline(1.0, color=MUTED, lw=0.95, ls=":", zorder=2)
    ax_w.axhline(e_inv, color=MUTED, lw=0.95, ls=":", zorder=2)
    ax_w.scatter([1.0], [e_inv], s=64, color=GUINDA, edgecolor=PANEL, lw=1.3, zorder=7)
    ax_w.annotate(
        "Punto fijo de Weibull:\nt / η = 1 ⇒ S(η) = e⁻¹ ≈ 0.368\nMayor β implica caída más abrupta",
        xy=(1.0, e_inv),
        xytext=(1.12, 0.56),
        fontsize=8.0,
        color=TEXTO,
        bbox={"boxstyle": "round,pad=0.36", "fc": PANEL, "ec": BORDE, "alpha": 0.96},
        arrowprops={"arrowstyle": "->", "color": TEXTO2, "lw": 1.0},
    )

    ax_w.text(
        0.03,
        0.04,
        "Prueba de razón de verosimilitudes (H₀: β₁ = β₂ = β₃)\nΛ = 4.70 (2 g.l.), p = 0.0955 · Marcas '|' = observaciones censuradas",
        transform=ax_w.transAxes,
        fontsize=7.6,
        color=TEXTO2,
        bbox={"boxstyle": "round,pad=0.34", "fc": BG, "ec": BORDE, "alpha": 0.96},
    )

    ax_w.set_xlim(0, 1.72)
    ax_w.set_ylim(-0.02, 1.05)
    ax_w.set_xlabel("Tiempo adimensional (t / η)", fontsize=8.8)
    ax_w.set_ylabel("Supervivencia S(t) = exp(−(t / η)^β)", fontsize=8.8)
    ax_w.set_title("Comparación adimensional: laboratorio frente a flota", loc="left", fontsize=10.8, fontweight="bold", pad=10, color=TEXTO)
    ax_w.legend(frameon=False, fontsize=7.8, loc="lower left", bbox_to_anchor=(0.01, 0.165), labelcolor=TEXTO2)

    # Panel derecho: supervivencia S(t) y tasa instantánea de retiro h(t) por clima
    ax_sf = fig.add_subplot(gs[0, 1])
    estilizar_eje(ax_sf, "both")
    ax_hf = fig.add_subplot(gs[1, 1], sharex=ax_sf)
    estilizar_eje(ax_hf, "both")

    t_anios = np.linspace(0.01, 22.0, 400)
    climas = [
        ("Campeche", "Campeche (27.4 °C · med. 8.5 a)", TERRACOTA),
        ("Sinaloa", "Sinaloa (25.7 °C · med. 9.2 a)", OCRE),
        ("Jalisco", "Jalisco (20.6 °C · med. 11.6 a)", TEAL),
        ("Ciudad de México", "CDMX (14.5 °C · med. 13.5 a)", AZUL),
    ]
    ax_sf.axhline(0.5, color=MUTED, lw=0.95, ls="--", zorder=2)

    for ent, lbl, col in climas:
        fila = bev_f.loc[ent]
        bf, ef = float(fila["beta_flota"]), float(fila["eta_flota_anios"])
        s_t = W.supervivencia(t_anios, bf, ef)
        h_t = (bf / ef) * np.power(t_anios / ef, bf - 1.0)
        ax_sf.plot(t_anios, s_t, color=col, lw=2.2, label=lbl, zorder=4)
        ax_hf.plot(t_anios, h_t, color=col, lw=2.1, zorder=4)
        med = float(fila["mediana_anios"])
        ax_sf.scatter([med], [0.5], s=36, color=col, edgecolor=PANEL, lw=1.0, zorder=5)

    m_camp = float(bev_f.loc["Campeche", "mediana_anios"])
    m_cdmx = float(bev_f.loc["Ciudad de México", "mediana_anios"])
    ax_sf.annotate(
        "",
        xy=(m_cdmx, 0.50),
        xytext=(m_camp, 0.50),
        arrowprops={"arrowstyle": "<->", "color": TEXTO, "lw": 1.3},
    )
    ax_sf.text(
        (m_camp + m_cdmx) / 2.0,
        0.37,
        "+5.0 años",
        ha="center",
        va="center",
        fontsize=8.2,
        fontweight="bold",
        color=TEXTO,
        bbox={"boxstyle": "round,pad=0.22", "fc": PANEL, "ec": BORDE, "alpha": 0.96},
        zorder=6,
    )

    ax_sf.set_ylim(-0.02, 1.05)
    ax_sf.set_ylabel("Supervivencia de flota S(t)", fontsize=8.6)
    ax_sf.set_title("Retiro efectivo de flota BEV por clima (batería y vehículo)", loc="left", fontsize=10.6, fontweight="bold", pad=8, color=TEXTO)
    ax_sf.legend(frameon=False, fontsize=7.8, loc="upper right", labelcolor=TEXTO2)

    ax_hf.set_xlim(0, 20.5)
    ax_hf.set_ylim(0, 0.85)
    ax_hf.set_xlabel("Edad de la cohorte (años desde la venta)", fontsize=8.8)
    ax_hf.set_ylabel("Tasa de falla h(t) (1/año)", fontsize=8.6)
    ax_hf.set_title("Tasa instantánea de retiro h(t) = (β/η)(t/η)^(β−1)", loc="left", fontsize=10.1, fontweight="bold", pad=6, color=TEXTO)
    ax_hf.text(
        0.9,
        0.61,
        "Desgaste creciente (β > 1):\nen entidades cálidas la tasa de retiro\naumenta ~5 años antes.",
        fontsize=7.8,
        color=TEXTO2,
        bbox={"boxstyle": "round,pad=0.35", "fc": BG, "ec": BORDE, "alpha": 0.96},
    )

    fig.savefig(salida / "06_weibull_celda_a_flota.png", dpi=240, facecolor=BG)
    plt.close(fig)


def main() -> None:
    configurar_rc()
    SALIDA.mkdir(parents=True, exist_ok=True)
    for fn in (
        fig_01_hero,
        fig_02_mapa_clima,
        fig_03_segunda_vida,
        fig_04_duelo_modelos,
        fig_05_carbono_sobol,
        fig_06_weibull_flota,
    ):
        fn(SALIDA)
        print("Generada:", fn.__name__)
    print("Figuras editoriales guardadas en", SALIDA.relative_to(RAIZ))


if __name__ == "__main__":
    main()

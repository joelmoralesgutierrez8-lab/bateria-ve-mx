<div align="center">

# ¿Adónde van las baterías?

**Trazabilidad, pronóstico y gestión del fin de vida de baterías de vehículos eléctricos e híbridos en México (2016–2035 · horizonte 2040)**

Línea 2 · Gestión inteligente de baterías (VE / híbridos) · Metodología DMAIC

Instituto Politécnico Nacional · Proyecto interdisciplinario de la Licenciatura en Ciencia de Datos e Ingeniería en Sistemas Automotrices

[![CI](https://github.com/joelmoralesgutierrez8-lab/bateria-ve-mx/actions/workflows/ci.yml/badge.svg)](https://github.com/joelmoralesgutierrez8-lab/bateria-ve-mx/actions/workflows/ci.yml)

`Python 3.12` · `uv.lock` · `semilla 42` · `54 pruebas` · `10 fuentes públicas` · `México 2016–2035 (horizonte 2040)`

[Tablero interactivo](https://raw.githack.com/joelmoralesgutierrez8-lab/bateria-ve-mx/main/index.html) ·
[Extenso técnico HTML](https://raw.githack.com/joelmoralesgutierrez8-lab/bateria-ve-mx/main/docs/extenso_bateria_ve_mx.html) ·
[Versión LaTeX / PDF](docs/latex/) ·
[Propuesta DMAIC](docs/propuesta_mejorada.md) ·
[Marco legal](docs/marco_regulatorio.md) ·
[API estática JSON](https://raw.githack.com/joelmoralesgutierrez8-lab/bateria-ve-mx/main/api-estatica/index.json)

</div>

<p align="center">
  <img src="resultados/figuras/readme/01_hero_panorama_mx.png" width="100%" alt="Panorama nacional del fin de vida de baterías de vehículos eléctricos e híbridos en México 2024–2040">
</p>

> **Resumen ejecutivo.** Entre 2026 y 2035 saldrán de los vehículos en México aproximadamente 400 mil baterías (39,223 t), alcanzando **11,356 t/año en 2035**, con 56.2% del volumen concentrado en Ciudad de México, Estado de México, Jalisco y Nuevo León. Actualmente el país registra **0 t/año de capacidad autorizada de reciclaje para baterías de litio** (frente a 2.02 millones t/año para plomo-ácido) y carece de una norma específica que obligue a registrar estos paquetes o medir su estado de salud (SoH). No obstante, **88.2% del peso retirado en 2035** conserva capacidad aprovechable para reúso o segunda vida estacionaria —lo que pospone entre 3 y 7 años la demanda de reciclaje—, pero sin trazabilidad no existe mecanismo técnico ni jurídico para distinguir qué batería puede reutilizarse y cuál requiere procesamiento.

## Contenido

1. [Planteamiento del problema y causa raíz](#1-planteamiento-del-problema-y-causa-raíz)
2. [Alcance y desarrollo del proyecto (Fases 1–8 y Línea 2)](#2-alcance-y-desarrollo-del-proyecto-fases-18-y-línea-2)
3. [Resultados principales y evidencia gráfica](#3-resultados-principales-y-evidencia-gráfica)
4. [Respaldo matemático y estadístico](#4-respaldo-matemático-y-estadístico)
5. [Marco regulatorio y propuesta de gestión](#5-marco-regulatorio-y-propuesta-de-gestión)
6. [Auditoría de fuentes, verificación y limitaciones](#6-auditoría-de-fuentes-verificación-y-limitaciones)
7. [Reproducción, estructura del repositorio y API](#7-reproducción-estructura-del-repositorio-y-api)
8. [Autoría y criterios de trabajo](#8-autoría-y-criterios-de-trabajo)

---

## 1. Planteamiento del problema y causa raíz

### Contexto y pregunta guía

En México no existe un registro público que permita saber cuántas baterías de vehículos eléctricos de batería (BEV), híbridos enchufables (PHEV) e híbridos convencionales (HEV) se retiran del parque vehicular cada año, en qué estado de salud se encuentran ni cuál es su destino final. Entre 2016 y 2025 las ventas anuales de vehículos híbridos y eléctricos crecieron 18 veces, pasando de **8,265 unidades a 149,031** (22,208 BEV, 13,722 PHEV y 113,101 HEV; INEGI RAIAVL). De acuerdo con el modelo de cohortes desarrollado en este repositorio, los retiros anuales pasarán de cerca de 6 mil paquetes en 2026 a **103 mil en 2035** (intervalo 90%: 90–124 mil).

**Pregunta guía:** *¿Cuántas baterías llegarán al final de su vida útil en cada entidad federativa entre 2026 y 2035, en qué condición de salud, y existe capacidad autorizada suficiente para reutilizarlas o reciclarlas?*

### Hipótesis contrastadas

| Hipótesis | Resultado | Evidencia cuantitativa |
|---|---|---|
| 1. Las bajas se concentran en pocas entidades | Confirmada | En 2035, CDMX (3,131 t), Estado de México (1,114 t), Jalisco (1,102 t) y Nuevo León (1,031 t) concentran 56.2% del total nacional. |
| 2. En entidades cálidas la batería dura menos | Confirmada en el modelo | En la simulación de flota con cinética de Arrhenius, la vida mediana de la batería BEV es de 9.7 años en los 9 estados con media $\ge 24\ ^\circ\text{C}$ frente a 15.8 años en los 23 restantes. |
| 3. La capacidad de reciclaje autorizada es menor que las bajas | Confirmada (déficit total) | SEMARNAT registra 0 t/año autorizadas para reciclaje de litio en las 32 entidades (de 181 autorizaciones de reciclaje de residuos peligrosos, ninguna corresponde a litio). |

### Análisis de causa raíz (5 porqués y marco legal)

La causa raíz identificada es la **ausencia de trazabilidad de la batería desde la venta hasta su disposición final** (respaldada en [`docs/propuesta_mejorada.md`](docs/propuesta_mejorada.md) mediante diagrama de Ishikawa en seis ejes: regulación, infraestructura, datos, economía, tecnología y sociedad):

1. **Baterías sin destino verificable:** se desconoce el volumen retirado, su estado de salud y su distribución por entidad.
2. **Falta de registro federal:** los planes de manejo de residuos de manejo especial solo se presentan ante los gobiernos estatales *"para efectos de su conocimiento"* (LGPGIR art. 33).
3. **Zona gris normativa:** el ion-litio se clasifica como residuo de manejo especial (LGPGIR art. 19 fracc. IX; NOM-161 modificada en 2014) salvo que exhiba características CRETIB (NOM-052), pero no figura en la lista de residuos peligrosos con plan de manejo obligatorio (LGPGIR art. 31, que sí nombra a los acumuladores de plomo) ni en el Listado 5 de la NOM-052.
4. **Infraestructura orientada a plomo-ácido:** existen 2.02 millones t/año autorizadas para reciclaje de plomo frente a 0 t/año para litio. Aunque la Ley General de Economía Circular (DOF 19-01-2026) incorpora la responsabilidad extendida del productor (REP), su aplicación depende de acuerdos sectoriales aún inexistentes para baterías.
5. **Ausencia de línea base cuantitativa:** sin estimaciones abiertas por entidad resulta difícil dimensionar la inversión en plantas ni priorizar instrumentos regulatorios. Este trabajo constituye una primera cuantificación pública, desagregada por entidad y completamente reproducible.

### Estructura metodológica (DMAIC)

| Etapa | Actividades realizadas | Fases | Entregables principales | Estado |
|---|---|---|---|---|
| Definir | Planteamiento del problema, alcance nacional (32 entidades), periodo 2016–2035 (horizonte 2040), hipótesis y causa raíz | Planteamiento | `docs/propuesta_mejorada.md` | Concluido |
| Medir | Recolección de 10 fuentes públicas y compilación de 7 actores de litio, control SHA-256, ETL, tabla de faltantes y correcciones de datos | Fases 1–2 | `etl/`, `datos/fichas/`, `datos/manifiesto_descargas.csv` | Concluido |
| Analizar | Weibull con censura, Arrhenius y flota, Curva S, 6 modelos de series de tiempo, convolución de cohortes, MLP SoH, Monte Carlo, Sobol y NDVI | Fases 3–6 y 7 (ética) | `modelos/`, `resultados/fase3..7/` | Concluido |
| Mejorar | Clasificación de segunda vida (80–70% SoH), reciclaje retrasado, brecha SEMARNAT, sensibilidad al umbral de 70%, marco legal MX vs. UE y propuesta | Fase 7 (Línea 2) | `resultados/segunda_vida/`, `resultados/brecha/`, `docs/marco_regulatorio.md` | Concluido |
| Controlar | Empaquetado `uv`, CLI multiplataforma, 54 pruebas automatizadas, CI (Linux y Windows), Docker, tablero web, API y documentos HTML/LaTeX | Fase 8 e ingeniería | `pyproject.toml`, `herramientas/cli.py`, `api/`, `index.html`, `docs/latex/` | Operativo |

---

## 2. Alcance y desarrollo del proyecto (Fases 1–8 y Línea 2)

```mermaid
flowchart LR
  subgraph F12["Fases 1–2 · Datos y trazabilidad (10 fuentes)"]
    A["INEGI · SEMARNAT · CENACE · NASA PCoE<br/>CALCE · Oxford · NASA POWER<br/>USGS · Landsat 8/9 · GREET"] --> B["ETL reproducible<br/>tablas tidy + SHA-256<br/>sin imputación silenciosa"]
  end

  subgraph F35["Fases 3–5 · Vida útil, ventas y SoH"]
    B --> C["Detección EoL por celda (80% SoH)<br/>mediana móvil + censura"]
    C --> D["Weibull MLE con censura<br/>bootstrap B=2,000 + Wilks"]
    D --> E["Escalamiento celda a flota<br/>Arrhenius mensual + calendario<br/>20,000 vehículos por entidad"]
    B --> F["Ventas 2016–2040<br/>Curva S + 6 modelos corto plazo<br/>origen móvil + MASE log"]
    E --> G["Convolución de cohortes<br/>retiros por entidad y año"]
    F --> G
    B --> H["MLP SoH en NumPy (5 semillas)<br/>validación por celda + 24 a 43 °C"]
  end

  subgraph F67["Fases 6–7 · Ciclo de vida, ética y Línea 2"]
    G --> I["LCA CO2e/km · Monte Carlo (20k)<br/>Sobol (122,880 evals) + NDVI minas"]
    E --> I
    G --> K["Línea 2: reúso (>80%), segunda vida (80–70%)<br/>y reciclaje retrasado (3–7 años)"]
    C --> K
    K --> L["Brecha estatal SEMARNAT (937 permisos)<br/>y análisis legal MX frente a UE"]
    B --> L
  end

  subgraph F8["Fase 8 · Entregables e ingeniería"]
    I --> M["9 figuras técnicas + 6 editoriales<br/>Extenso HTML/LaTeX · Tablero · API JSON<br/>CLI bateria-ve-mx · 54 pruebas · CI · Docker"]
    L --> M
    H --> M
  end
```

### Resumen técnico de lo implementado por bloque

- **Fases 1–2 · Ingesta, limpieza y auditoría de datos (`etl/`):** descarga y verificación mediante huella criptográfica SHA-256 (`datos/manifiesto_descargas.csv`) de 10 fuentes públicas más 7 actores de litio en México; estandarización a claves INEGI de las 32 entidades; tabla de datos faltantes sin imputación; generación automática de fichas en `datos/fichas/`; y corrección documentada de cuatro anomalías detectadas en los archivos originales (capacidad acumulada Arbin en CALCE, truncamiento del archivo `.mat` de Oxford detectado por bloques `zlib`, exclusión justificada de 22 celdas de NASA PCoE y descarte de una escena corrupta LC09 de Landsat).
- **Fase 3 · Vida útil y flujo de retiros (`modelos/vida_util/`, `modelos/flujo_eol/`):** detección robusta de fin de vida al 80% de SoH con censura por la derecha; ajuste Weibull por máxima verosimilitud, bootstrap por celda ($B = 2{,}000$) y prueba de razón de verosimilitudes de forma común ($\Lambda$ de Wilks); simulación Monte Carlo de 20,000 vehículos por entidad y tipo integrando temperatura mensual NASA POWER (Arrhenius promediado mes a mes conforme a la desigualdad de Jensen), ciclado equivalente, envejecimiento calendario armónico y riesgos competitivos con la vida del automóvil; y convolución discreta de cohortes convertida a MWh y toneladas.
- **Fases 3–4 · Proyección de ventas y series de tiempo (`modelos/ventas/`, `modelos/ejecutar_series.py`):** curva S de sustitución tecnológica (Fisher–Pry) linealizada por logit con pesos binomiales (método delta) bajo tres escenarios explícitos de saturación ($s_{\max}$ bajo, base y alto) y *backtest* 2023–2025; diagnósticos STL, ADF, KPSS y Ljung–Box; y comparación a 12 meses de seis modelos (Naive estacional, Deriva estacional, SARIMA, ETS amortiguado, LightGBM directo y LSTM en PyTorch) con validación de origen móvil (24 orígenes, 222 pronósticos por modelo y tipo), MASE en escala logarítmica y verificación de cobertura real de intervalos.
- **Fase 5 · Predicción de estado de salud (`modelos/soh/`):** perceptrón multicapa ($d \to 32 \to 16 \to 1$) implementado desde cero en NumPy con inicialización de He, ReLU, regularización $L_2$, retropropagación explícita y optimizador Adam en un ensamble de 5 semillas; validación dejando una celda fuera (*Leave-One-Cell-Out*) en CALCE, NASA 24 °C y Oxford, más una prueba de transferencia térmica fuera de dominio (entrenamiento a 24 °C, evaluación a 43 °C).
- **Fases 6–7 · Ciclo de vida, sensibilidad y distribución de impactos (`modelos/riesgo/`, `modelos/ejecutar_etica.py`):** modelo de emisiones de ciclo de vida en g CO₂e/km (BEV frente a gasolina, reemplazo probabilístico de batería y punto de equilibrio $D^*$) con 20,000 corridas Monte Carlo en cuatro escenarios de descarbonización de red eléctrica; análisis de sensibilidad global de Sobol (estimadores de Saltelli y Jansen, $N = 8{,}192$, 122,880 evaluaciones, verificado con la función analítica de Ishigami); monitoreo satelital de NDVI (Landsat 8/9, 2014–2025) en Cananea, Bacadéhuachi y Molango con pruebas Mann–Kendall y pendiente Theil–Sen; y revisión de minerales críticos con USGS 2026.
- **Fase 7 (Línea 2) · Segunda vida, brecha de reciclaje y marco legal (`modelos/segunda_vida/`, `etl/semarnat.py`, `docs/marco_regulatorio.md`):** cálculo del margen adicional entre 80% y 70% de SoH por celda con bootstrap estratificado y sensibilidad (10%, 20%, 30%); clasificación estatal de destinos (SoH > 80%, segunda vida 80–70%, reciclaje directo); modelo de reciclaje retrasado (3–7 años con adopción de 0%, 50% y 100%); análisis de sensibilidad al umbral de retiro (80% frente a 70% de SoH); auditoría de 937 autorizaciones oficiales de SEMARNAT (Rubros 1–14) frente a la demanda estatal en 2035; y análisis jurídico comparado de seis documentos oficiales mexicanos y el Reglamento (UE) 2023/1542.
- **Fase 8 · Entregables e ingeniería de software (`api/`, `herramientas/cli.py`, `docs/`, `pyproject.toml`):** tablero estático (`index.html`), 17 endpoints JSON estáticos (`api-estatica/`), API HTTP local de solo lectura (`api/servidor.py`) con filtros y protección contra *path traversal*; generadores automáticos del documento técnico en HTML con KaTeX (`modelos/generar_extenso.py`) y en LaTeX/PDF (`modelos/generar_extenso_latex.py`); empaquetado con `pyproject.toml` y `uv.lock`, CLI multiplataforma (`bateria-ve-mx`), 54 pruebas automatizadas (`pytest` y `unittest`), verificación con `ruff`, integración continua en GitHub Actions (Linux y Windows) y `Dockerfile`.

---

## 3. Resultados principales y evidencia gráfica

### 3.1 Síntesis cuantitativa (escenario base, mediana P50)

| Indicador | Resultado principal | Banda de incertidumbre / sensibilidad |
|---|---|---|
| Ventas observadas (INEGI RAIAVL) | 8,265 (2016) a **149,031** (2025) | 2025: 22,208 BEV · 13,722 PHEV · 113,101 HEV |
| Baterías retiradas por año | 330 t (2026) · 2,137 t (2030) · **11,356 t (2035)** | 2035: 90–124 mil unidades · 7,202–18,962 t (IC 90%) |
| Volumen acumulado 2026–2035 | ~400 mil baterías · **39,223 t** | Con retiro al 70% de SoH: 32,944 t (−16%) |
| Horizonte 2040 | **38,657 t/año** (~274 mil unidades · 5,465 MWh) | Escenario bajo: 30,697 t · escenario alto: 43,823 t |
| Destino del volumen en 2035 | 5,305 t con SoH > 80% · 4,711 t segunda vida · 1,340 t reciclaje directo (HEV) | **88.2%** apto para reúso o segunda vida (100% sin HEV; 81% con margen mínimo de 30%) |
| Reciclaje retrasado en 2035 | Baja de 11,356 t (0% adopción) a 7,294 t (50%) y **3,232 t (100%)** | En 2026–2035 pospone 28,538 t entre 3 y 7 años |
| Reciclaje autorizado de litio (SEMARNAT) | **0 t/año** en las 32 entidades | 56 autorizaciones de acopio en 15 estados · 2.02 millones t/año autorizadas para plomo-ácido |
| Concentración territorial (2035) | CDMX (3,131 t) · Edomex (1,114 t) · Jalisco (1,102 t) · NL (1,031 t) | **56.2%** del volumen nacional en 4 entidades |
| Efecto del clima en batería BEV | **9.7 años** en estados $\ge 24\ ^\circ\text{C}$ frente a **15.8 años** en el resto | Extremos: Campeche (9.0 a), Yucatán (9.1 a) vs. CDMX (20.1 a), Tlaxcala (20.5 a) |
| Ciclo de vida CO₂e/km (red actual) | BEV **147 g** frente a gasolina **276 g** (**−45.4%**) | IC 90%: 22.8–59.9% · P(BEV < gasolina) = 99.5% · equilibrio: 26,781 km |
| Reparto de emisiones BEV | 46.8% fabricación (68.9 g/km) · 53.2% uso eléctrico (78.3 g/km) | Por red: −41.0% (fósil), −45.5% (actual), −60.3% (limpia), −66.8% (muy limpia) |

Cinco hallazgos merecen destacarse por su implicación técnica y de política pública:

1. **Asimetría entre plomo-ácido y litio:** el país cuenta con 7.05 millones t/año de capacidad autorizada de reciclaje de residuos peligrosos (Rubro 1, 181 permisos), de los cuales 2.02 millones t/año corresponden a acumuladores de plomo-ácido, pero **0 t/año a baterías de litio**. Las 56 autorizaciones que mencionan litio en 15 estados son únicamente de acopio temporal.
2. **Diferencia entre retiro vehicular y llegada a reciclaje:** en 2035, 46.7% del peso retirado sale del automóvil con SoH superior a 80% porque el vehículo llega antes al fin de su vida útil, y otro 41.5% es apto para segunda vida entre 80% y 70% de SoH. Regular la segunda vida reduce hasta 71.5% la presión sobre plantas de reciclaje en 2035.
3. **Dos regímenes de durabilidad dentro del mismo país:** la temperatura media anual divide a México en dos patrones distintos; en estados cálidos ($\ge 24\ ^\circ\text{C}$, como Sinaloa o Yucatán) entre 77% y 81% de los retiros de BEV se deben a degradación de la batería, mientras que en Ciudad de México solo ocurre en 20% de los casos.
4. **Superioridad de modelos parsimoniosos en muestras cortas y fuera de dominio:** en series mensuales de ventas (~130 observaciones), SARIMA supera a LSTM en BEV y HEV; en predicción de SoH fuera de la temperatura de entrenamiento (24 °C a 43 °C), una extrapolación lineal (0.66 pp RMSE) supera a un ensamble neuronal MLP (1.16 pp RMSE).
5. **Robustez del beneficio climático del vehículo eléctrico:** incluso con una red eléctrica 15% más intensiva en combustibles fósiles que la observada actualmente en CENACE (479 g CO₂e/kWh), el eléctrico mantiene una reducción mediana de 41.0% por kilómetro (probabilidad de emitir menos: 99.3%).

---

### 3.2 Distribución geográfica, clima y brecha estatal

<p align="center">
  <img src="resultados/figuras/readme/02_mapa_clima_retiros_mx.png" width="100%" alt="Distribución espacial de retiros 2035, vida útil por Arrhenius y zonas mineras">
</p>

La logística de fin de vida en México enfrenta simultáneamente alta concentración metropolitana y disparidad climática. Las cuatro entidades con mayor parque vehicular concentran 5,378 t en 2035 (56.2%), mientras que Sinaloa (584 t) y Yucatán (435 t) combinan volúmenes relevantes con vidas útiles de batería de 9.8 y 9.1 años respectivamente, sin ninguna autorización de reciclaje ni de acopio de litio registrada ante SEMARNAT.

<p align="center">
  <img src="resultados/figuras/9_brecha_reciclaje_estatal.png" width="82%" alt="Brecha de reciclaje de litio por entidad federativa en 2035">
</p>

---

### 3.3 Segunda vida, reciclaje retrasado y sensibilidad al umbral de retiro

<p align="center">
  <img src="resultados/figuras/readme/03_segunda_vida_y_retraso.png" width="100%" alt="Reciclaje retrasado según adopción de segunda vida, margen 80 a 70 por ciento por celda y sensibilidad al umbral">
</p>

Las 12 celdas de laboratorio determinables superan un margen adicional de 20% entre 80% y 70% de SoH ($p_{\text{apta}} = 1.00$; bajo un criterio más estricto de 30%, $p_{\text{apta}} = 0.55$, IC 90%: 0.40–0.70). Incorporar estas baterías a aplicaciones estacionarias no elimina el reciclaje, pero desplaza entre 3 y 7 años su llegada a planta: la demanda acumulada de reciclaje en 2026–2035 baja de 39,223 t (0% adopción) a 24,954 t (50%) o 10,685 t (100%). Al modificar el umbral de retiro vehicular de 80% a 70% de SoH (alineado con garantías comerciales), los retiros anuales de 2035 disminuyen 16% (de 11,356 t a 9,499 t), pero el déficit frente a 0 t/año autorizadas permanece completo.

---

### 3.4 Supervivencia de Weibull: de celdas de laboratorio a la flota nacional

<p align="center">
  <img src="resultados/figuras/readme/06_weibull_celda_a_flota.png" width="100%" alt="Supervivencia adimensional de Weibull en laboratorio y supervivencia y tasa de falla de flota por clima">
</p>

| Conjunto | Celdas (fallas / censuradas) | $\hat{\beta}$ (IC 90%) | $\hat{\eta}$ (IC 90%) | B10 | Mediana | CV | Réplicas descartadas |
|---|---:|---:|---:|---:|---:|---:|---:|
| CALCE (25 °C, ciclos completos 1C) | 6 (6 / 0) | 13.04 (10.98–25.18) | 556 (522–583) | 468 | 541 | 0.094 | 0 / 2,000 |
| NASA PCoE (24 °C, ciclos 2 A) | 12 (4 / 8) | 4.51 (3.68–14.85) | 103 (75–120) | 62 | 95 | 0.254 | 202 / 2,000 |
| Oxford (40 °C, manejo urbano Artemis) | 8 (4 / 4) | 8.32 (5.61–28.44) | 7,463 (6,629–8,371) | 5,695 | 7,142 | 0.143 | 178 / 2,000 |

La prueba de razón de verosimilitudes de forma común arroja $\hat{\beta}_{\text{común}} = 7.43$, $\Lambda = 4.70$ con 2 grados de libertad y $p = 0.0955$ (no se rechaza $H_0$ al 5%, si bien con 26 celdas la aproximación $\chi^2$ es gruesa). Al trasladar los parámetros a la flota mexicana, la heterogeneidad del uso y del clima reduce $\beta$ de 13.04 a un rango de **3.30–4.53**, dispersando el calendario real de retiros.

---

### 3.5 Validación fuera de muestra: pronóstico de ventas y predicción de SoH

<p align="center">
  <img src="resultados/figuras/readme/04_duelo_modelos_y_soh.png" width="100%" alt="Validación de origen móvil en series de ventas y evaluación térmica de la red neuronal SoH">
</p>

- **Series de ventas a 12 meses (24 orígenes móviles, 222 pronósticos por modelo y tipo):** SARIMA obtiene el menor MASE en escala logarítmica para **BEV (0.371)** y **HEV (0.285)**; LightGBM directo aventaja marginalmente en **PHEV (0.888 frente a 0.897 de deriva estacional)**; la LSTM queda última en BEV (0.723) y HEV (0.664). Las tres series presentan tendencia dominante ($F_T \in [0.94, 0.98]$), estacionalidad débil ($F_S \in [0.19, 0.28]$) y comportamiento $I(1)$ confirmado conjuntamente por ADF y KPSS. En cobertura de intervalos al 90% de SARIMA, BEV y HEV cubren 100% (bandas conservadoras), mientras que PHEV cubre 56.8% por el incremento abrupto observado en 2026.
- **Predicción de SoH y cambio de dominio térmico:** en validación dejando una celda fuera dentro del rango de temperatura de entrenamiento, el ensamble de 5 redes MLP en NumPy logra el menor RMSE en los tres conjuntos (**3.17 pp** en CALCE, **1.39 pp** en NASA 24 °C y **0.45 pp** en Oxford). Sin embargo, al entrenar en NASA a 24 °C y evaluar en NASA a 43 °C (104 ventanas), el error del MLP sube a **1.16 pp** frente a **0.66 pp** de la extrapolación lineal. Esto muestra que un modelo de aprendizaje automático ajustado en laboratorio templado no debe trasladarse sin recalibración a climas cálidos.

---

### 3.6 Emisiones de ciclo de vida, índices de Sobol e impactos territoriales

<p align="center">
  <img src="resultados/figuras/readme/05_carbono_sobol_y_breakeven.png" width="100%" alt="Emisiones de ciclo de vida por escenario de red eléctrica e índices globales de Sobol">
</p>

- **Sensibilidad global de Sobol ($\sum S_1 = 0.91$, modelo casi aditivo):** la varianza del ahorro de carbono ($e^{\text{gas}} - e^{\text{BEV}}$) está dominada por el rendimiento del vehículo de gasolina comparado ($S_T = 0.530, S_1 = 0.490$) y por la vida útil del vehículo ($S_T = 0.233, S_1 = 0.146$), seguidos de la vida de la batería ($0.094$) y el kilometraje anual ($0.084$). La intensidad de red aparece baja dentro de Sobol ($S_T = 0.004$) porque ahí solo oscila en el rango observado recientemente en CENACE (393–442 g/kWh), mientras que entre escenarios de política energética modifica la reducción mediana de **41.0% a 66.8%**.
- **Vegetación en zonas mineras (Landsat 8/9, NDVI 2014–2025) y minerales críticos (USGS 2026):** Cananea, Son. (cobre) registra una caída estadísticamente significativa de NDVI (**−22.9%**, $\tau = -0.879$, $p < 0.001$, pendiente Theil–Sen $-0.0056/\text{año}$), en tanto Bacadéhuachi, Son. (litio, −2.0%, $p = 0.381$) y Molango, Hgo. (manganeso, −2.1%, $p = 0.116$) no presentan tendencia significativa. Sin sitios de control ni covariables de precipitación, la tendencia de Cananea no prueba causalidad minera y puede estar influida por la sequía del noroeste. En minerales, USGS 2026 reporta producción mexicana de grafito natural (740 t en 2025; reservas de 3.1 Mt) y exportaciones de grafito, manganeso y níquel hacia Estados Unidos, sin producción comercial de litio.

<details>
<summary><b>Galería de las 9 figuras técnicas originales</b> (incluidas en el documento extenso HTML y en la versión LaTeX/PDF)</summary>
<br>
<p align="center">
  <img src="resultados/figuras/1_toneladas_retiradas.png" width="49%" alt="Figura 1: Toneladas de baterías retiradas">
  <img src="resultados/figuras/2_co2_por_escenario_red.png" width="49%" alt="Figura 2: Emisiones de CO2 por escenario de red">
</p>
<p align="center">
  <img src="resultados/figuras/3_vida_bateria_vs_clima.png" width="49%" alt="Figura 3: Vida de la batería frente al clima">
  <img src="resultados/figuras/4_ndvi_minas.png" width="49%" alt="Figura 4: NDVI en zonas mineras">
</p>
<p align="center">
  <img src="resultados/figuras/5_weibull_supervivencia.png" width="98%" alt="Figura 5: Kaplan-Meier frente a Weibull ajustada">
</p>
<p align="center">
  <img src="resultados/figuras/6_curva_s_participacion.png" width="49%" alt="Figura 6: Curva S de participación de mercado">
  <img src="resultados/figuras/7_validacion_mase.png" width="49%" alt="Figura 7: Validación MASE en series de tiempo">
</p>
<p align="center">
  <img src="resultados/figuras/8_sobol.png" width="49%" alt="Figura 8: Índices de sensibilidad de Sobol">
  <img src="resultados/figuras/9_brecha_reciclaje_estatal.png" width="49%" alt="Figura 9: Brecha estatal de reciclaje de litio">
</p>
</details>

---

## 4. Respaldo matemático y estadístico

Cada estimación del repositorio corresponde a un modelo explícito implementado en `modelos/` y verificado mediante pruebas automatizadas en `tests/`. Las deducciones completas y las tablas intermedias figuran en [`docs/extenso_bateria_ve_mx.html`](docs/extenso_bateria_ve_mx.html) y [`docs/latex/extenso_bateria_ve_mx.pdf`](docs/latex/extenso_bateria_ve_mx.pdf).

### 4.1 Estado de salud (SoH), suavizado robusto y detección de fin de vida

Dada la capacidad medida $Q_n$ en el ciclo $n$, se define el estado de salud normalizando respecto a la mediana de los primeros cinco ciclos válidos (estimador con punto de quiebre de 50%, insensible a lecturas iniciales anómalas como un registro de 0.07 Ah en celdas NASA de 2 Ah):

$$
\mathrm{SoH}_n = \frac{Q_n}{Q_{\text{ref}}}, \qquad Q_{\text{ref}} = \operatorname{mediana}\{Q_1, \dots, Q_5\}
$$

Para filtrar picos transitorios de relajación sin desplazar la tendencia, se aplica una mediana móvil centrada de ventana cinco, $\tilde{S}_n = \operatorname{mediana}\{\mathrm{SoH}_{n-2}, \dots, \mathrm{SoH}_{n+2}\}$. El fin de vida automotriz (EoL) se fija en el primer índice $n^*$ con cruce sostenido de tres puntos consecutivos debajo de 0.80, con interpolación lineal:

$$
\tilde{S}_{n^*},\ \tilde{S}_{n^*+1},\ \tilde{S}_{n^*+2} < 0.80 \implies t^* = t_{n^*-1} + \frac{0.80 - \tilde{S}_{n^*-1}}{\tilde{S}_{n^*} - \tilde{S}_{n^*-1}}\,(t_{n^*} - t_{n^*-1})
$$

Si la prueba finaliza sin cruzar el umbral, la celda se registra como observación censurada por la derecha $(t_i = c_i,\ \delta_i = 0)$; si cruza, $(t_i = t^*,\ \delta_i = 1)$.

*Implementación y prueba:* [`modelos/vida_util/eol_celdas.py`](modelos/vida_util/eol_celdas.py) · `tests/test_weibull.py` (`TestEol`, 3 pruebas).

### 4.2 Distribución de Weibull con censura por la derecha (MLE) y prueba de Wilks

Con parámetro de forma $\beta > 0$ y escala $\eta > 0$, para $t \ge 0$:

$$
F(t) = 1 - e^{-(t/\eta)^\beta}, \qquad S(t) = e^{-(t/\eta)^\beta}, \qquad f(t) = \frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta-1} e^{-(t/\eta)^\beta}, \qquad h(t) = \frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta-1}
$$

Sus momentos, cuantiles ($t_{0.10}$ = vida B10) y coeficiente de variación son:

$$
\mathbb{E}[T] = \eta\,\Gamma\!\left(1 + \frac{1}{\beta}\right), \qquad t_p = \eta\,[-\ln(1-p)]^{1/\beta}, \qquad \mathrm{CV} = \sqrt{\frac{\Gamma(1 + 2/\beta)}{\Gamma(1 + 1/\beta)^2} - 1}
$$

La tasa de falla $h(t) \propto t^{\beta-1}$ es creciente para $\beta > 1$ (desgaste físico), lo que descarta la distribución exponencial ($\beta = 1$, excluida por los IC 90% de los tres laboratorios). Además, por el teorema de Fisher–Tippett–Gnedenko, Weibull surge como distribución límite del mínimo de múltiples componentes (falla por el eslabón más débil). Bajo censura no informativa y con $d = \sum_{i=1}^n \delta_i$ eventos observados, la log-verosimilitud es:

$$
\ell(\beta, \eta) = d\ln\beta - d\beta\ln\eta + (\beta - 1)\sum_{i=1}^{n} \delta_i \ln t_i - \sum_{i=1}^{n} \left(\frac{t_i}{\eta}\right)^{\beta}
$$

Las condiciones de primer orden dan una raíz única en $\beta$ (maximizada de forma irrestricta en $(\ln\beta, \ln\eta)$ con Nelder–Mead seguido de BFGS):

$$
\hat{\eta}^{\,\beta} = \frac{1}{d}\sum_{i=1}^{n} t_i^{\beta}, \qquad \frac{1}{\beta} + \frac{1}{d}\sum_{i=1}^{n} \delta_i \ln t_i - \frac{\sum_{i=1}^{n} t_i^{\beta}\ln t_i}{\sum_{i=1}^{n} t_i^{\beta}} = 0
$$

Los intervalos al 90% se calculan por bootstrap no paramétrico remuestreando celdas completas ($B = 2{,}000$), descartando y contabilizando las réplicas degeneradas con menos de dos fallas distintas. Dado que $\beta$ es invariante ante cambios de escala temporal ($T' = cT$), la hipótesis de forma común $H_0: \beta_1 = \beta_2 = \beta_3$ se contrasta mediante la razón de verosimilitudes de Wilks:

$$
\Lambda = 2\,\big[\ell_{\text{libre}} - \ell_{\text{común}}\big] \xrightarrow{\ d\ } \chi^2_{k-1} \qquad (\Lambda = 4.70,\ \text{g.l.} = 2,\ p = 0.0955)
$$

*Implementación y prueba:* [`modelos/vida_util/weibull.py`](modelos/vida_util/weibull.py) · `tests/test_weibull.py` (`TestWeibull`, 9 pruebas).

### 4.3 Cinética de Arrhenius, desigualdad de Jensen y escalamiento a flota

Respecto a la temperatura de referencia de CALCE ($T_{\text{ref}} = 298.15\ \text{K}$, 25 °C), con $R = 8.314\ \text{J mol}^{-1}\text{K}^{-1}$ y $E_a \sim \mathrm{Triangular}(30, 50, 55)\ \text{kJ/mol}$, el factor de aceleración térmica y su promedio mensual son:

$$
\mathrm{AF}(T) = \exp\!\left[\frac{E_a}{R}\left(\frac{1}{T_{\text{ref}}} - \frac{1}{T}\right)\right], \qquad \overline{\mathrm{AF}} = \frac{1}{M}\sum_{m=1}^{M} \mathrm{AF}(T_m)
$$

Sea $g(T) = e^{a - c/T}$ con $c = E_a / R \approx 6{,}014\ \text{K}$. Su segunda derivada cumple:

$$
g''(T) = g(T)\,\frac{c}{T^3}\left(\frac{c}{T} - 2\right) > 0 \quad \Longleftrightarrow \quad \frac{c}{T} > 2 \qquad \left(\text{en el rango ambiental, } \frac{c}{T} \approx 20\right)
$$

Por convexidad estricta y la desigualdad de Jensen, $\mathbb{E}[\mathrm{AF}(T)] \ge \mathrm{AF}(\mathbb{E}[T])$: promediar primero la temperatura anual subestimaría la degradación en meses cálidos. Combinando ciclos equivalentes anuales $\mathrm{EFC} = \frac{\text{km/año}\cdot c_{\text{kWh/km}}\cdot f_e}{C}$, el factor laboratorio a vehículo $\phi \sim U(1, 2)$, el envejecimiento calendario $L_{\text{cal}} \sim \mathrm{Triangular}(15, 20, 25)$ años por suma de tasas de pérdida y el riesgo competitivo con la vida del vehículo $T_{\text{veh}} \sim \mathrm{Weibull}(\beta = 3, \eta = 16)$:

$$
T_{\text{cic}} = \frac{N\cdot\phi}{\mathrm{EFC}\cdot\overline{\mathrm{AF}}}, \qquad T_{\text{cal}} = \frac{L_{\text{cal}}}{\overline{\mathrm{AF}}}, \qquad T_{\text{bat}} = \left(\frac{1}{T_{\text{cic}}} + \frac{1}{T_{\text{cal}}}\right)^{-1}, \qquad T = \min(T_{\text{bat}}, T_{\text{veh}})
$$

Para cualquier variable Weibull, $\ln T$ sigue una distribución de Gumbel con $\mathrm{Var}(\ln T) = \pi^2 / (6\beta^2)$, de modo que:

$$
\beta = \frac{\pi}{\sqrt{6}\;\mathrm{sd}(\ln T)}
$$

Al combinar la variabilidad de celda con las varianzas independientes de kilometraje, consumo, paquete y clima ($\ln T \approx \ln N + \ln\phi - \ln\mathrm{EFC} - \ln\overline{\mathrm{AF}}$), $\mathrm{sd}(\ln T)$ aumenta de 0.098 en laboratorio a 0.28–0.39 en flota, explicando analíticamente por qué $\beta$ desciende de 13.04 a 3.30–4.53.

*Implementación y prueba:* [`modelos/vida_util/arrhenius.py`](modelos/vida_util/arrhenius.py), [`modelos/vida_util/flota.py`](modelos/vida_util/flota.py) · `tests/test_weibull.py` (`test_jensen_promedio_de_af_mayor_que_af_del_promedio` y 2 pruebas adicionales).

### 4.4 Curva S de Fisher–Pry, método delta y no-identificabilidad del techo

Debido a que el mercado automotriz opera por reemplazo recurrente y no por primera adquisición única (modelo de Bass), se modela la participación $s(t)$ de cada tren motriz en las ventas totales mediante la ecuación logística de Fisher–Pry y su linealización logit:

$$
\frac{ds}{dt} = k\,s\left(1 - \frac{s}{s_{\max}}\right) \implies s(t) = \frac{s_{\max}}{1 + e^{-k(t - t_0)}}, \qquad \ln\!\left(\frac{s}{s_{\max} - s}\right) = k\,t - k\,t_0
$$

Para una proporción binomial observada $\hat{s}_t = n_t / M_t$, el método delta implica $\mathrm{Var}[\operatorname{logit}\hat{s}_t] \approx \frac{1}{M_t\,s_t(1 - s_t)} \approx \frac{1}{n_t}$ cuando $s_t$ es pequeña; por ello la regresión linealizada se pondera con $w_t = n_t$. En la etapa temprana de adopción ($t \ll t_0$):

$$
s(t) \approx s_{\max}\,e^{k(t - t_0)} \implies \ln s(t) \approx (\ln s_{\max} - k t_0) + k\,t
$$

Los datos históricos solo identifican la constante combinada $\ln s_{\max} - k t_0$ y no permiten separar $s_{\max}$ de $t_0$. En consecuencia, $s_{\max}$ se fija mediante tres escenarios (`bajo`, `base`, `alto`) y la incertidumbre en $(k, t_0)$ se estima con bootstrap de residuos ($B = 2{,}000$).

*Implementación y prueba:* [`modelos/ventas/curva_s.py`](modelos/ventas/curva_s.py) · `tests/test_weibull.py` (`TestCurvaS::test_recupera_k_y_t0`).

### 4.5 Series de tiempo, diagnósticos STL/ADF/KPSS y MASE logarítmico

Las ventas mensuales se transforman como $y_t = \ln(1 + V_t)$ para estabilizar una varianza que crece dos órdenes de magnitud. A partir de la descomposición STL ($y_t = T_t + S_t + R_t$), las fuerzas de tendencia y estacionalidad se miden como:

$$
F_T = \max\!\left(0,\ 1 - \frac{\mathrm{Var}(R_t)}{\mathrm{Var}(T_t + R_t)}\right), \qquad F_S = \max\!\left(0,\ 1 - \frac{\mathrm{Var}(R_t)}{\mathrm{Var}(S_t + R_t)}\right)
$$

La estacionariedad se verifica conjuntamente con ADF ($H_0$: raíz unitaria) y KPSS ($H_0$: estacionariedad), y los residuos de SARIMA se evalúan con el estadístico de Ljung–Box $Q = n(n+2)\sum_{k=1}^{12} \hat{\rho}_k^2 / (n - k)$. En validación de origen móvil (24 orígenes, horizonte $H = 12$, sin fuga de información futura), los seis modelos se comparan mediante el MASE en escala logarítmica:

$$
\mathrm{MASE} = \frac{\frac{1}{H}\sum_{h=1}^{H} \big|y_{o+h} - \hat{y}_{o+h}\big|}{\frac{1}{o-12}\sum_{t=13}^{o} \big|y_t - y_{t-12}\big|}
$$

*Implementación:* [`modelos/ventas/corto_plazo.py`](modelos/ventas/corto_plazo.py), [`modelos/ejecutar_series.py`](modelos/ejecutar_series.py).

### 4.6 Convolución discreta de cohortes y conversión a masa

Para una cohorte vendida durante el año $c$ (edad media $a = y - c$ en el año $y$), la probabilidad anual de retiro en la entidad $r$ y el flujo estatal resultante conforman una convolución discreta representable como matriz triangular superior de Toeplitz ($\mathbf{R} = \mathbf{V}\mathbf{M}$):

$$
p_r(a) = F_r\!\left(a + \tfrac{1}{2}\right) - F_r\!\left(\max\!\left(a - \tfrac{1}{2},\, 0\right)\right), \qquad R_r(y) = \sum_{c \le y} V_r(c)\,p_r(y - c)
$$

Las propiedades de no negatividad ($p_r(a) \ge 0$), conservación ($\sum_{a=0}^{\infty} p_r(a) = 1$) y cota causal ($\sum_{y' \le y} R(y') \le \sum_{c \le y} V(c)$) se comprueban automáticamente. La masa por paquete (en toneladas) se obtiene a partir de la capacidad $C$ (kWh) y la densidad gravimétrica a nivel paquete $\rho$ (Wh/kg; BEV/PHEV $\sim U(130, 170)$, HEV $\sim U(37, 80)$) mediante $\text{masa (t)} = C / \rho$.

*Implementación y prueba:* [`modelos/flujo_eol/convolucion.py`](modelos/flujo_eol/convolucion.py) · `tests/test_weibull.py` (`TestConvolucion`, 4 pruebas).

### 4.7 Perceptrón multicapa en NumPy (retropropagación, $L_2$ y Adam)

A partir de ventanas de $w$ valores relativos de SoH suavizado, el nivel actual $\tilde{S}_n$, la pendiente local, la temperatura y la posición normalizada ($d = w + 4$ rasgos), una red $d \to 32 \to 16 \to 1$ con inicialización de He ($W_\ell \sim \mathcal{N}(0, 2/\text{fan}_{\text{in}})$) predice el incremento $\Delta \tilde{S} = \tilde{S}_{n+h} - \tilde{S}_n$:

$$
\mathbf{a}_0 = \mathbf{x}, \qquad \mathbf{a}_\ell = \max\!\big(0,\ \mathbf{a}_{\ell-1} W_\ell + \mathbf{b}_\ell\big), \qquad \hat{y} = \mathbf{a}_2 W_3 + b_3
$$

La función objetivo incluye penalización $L_2$ ($\lambda = 10^{-4}$), optimizada con retropropagación explícita ($\boldsymbol{\delta}_3 = \frac{2}{n}(\hat{\mathbf{y}} - \mathbf{y})$) y Adam ($\alpha = 3\times 10^{-3}$, $\beta_1 = 0.9$, $\beta_2 = 0.999$, lotes de 128, 400 épocas):

$$
\mathcal{L} = \frac{1}{n}\sum_{i=1}^{n} (\hat{y}_i - y_i)^2 + \frac{\lambda}{2}\sum_{\ell=1}^{3} \|W_\ell\|_F^2, \qquad \frac{\partial\mathcal{L}}{\partial W_\ell} = \mathbf{a}_{\ell-1}^{\top}\boldsymbol{\delta}_\ell + \lambda W_\ell, \qquad \boldsymbol{\delta}_{\ell-1} = \big(\boldsymbol{\delta}_\ell W_\ell^{\top}\big) \odot \mathbb{1}[\mathbf{z}_{\ell-1} > 0]
$$

$$
m_t = \beta_1 m_{t-1} + (1 - \beta_1) g_t, \qquad v_t = \beta_2 v_{t-1} + (1 - \beta_2) g_t^2, \qquad \theta_t = \theta_{t-1} - \alpha \frac{m_t / (1 - \beta_1^t)}{\sqrt{v_t / (1 - \beta_2^t)} + \epsilon}
$$

Se entrenan cinco redes independientes (semillas 42–46) para obtener media y dispersión del ensamble, evaluadas dejando una celda completa fuera en cada pliegue.

*Implementación y prueba:* [`modelos/soh/red.py`](modelos/soh/red.py), [`modelos/soh/datos.py`](modelos/soh/datos.py) · `tests/test_weibull.py` (`TestRed`, 2 pruebas).

### 4.8 Ciclo de vida (CO₂e/km), equilibrio de carbono y sensibilidad de Sobol

Con huella de fabricación de la batería $B = C\,E_b\,(1 - \kappa)$, carrocería $G$, pérdidas de red $\lambda_{\text{T\&D}}$ y probabilidad $p$ de reemplazar la batería cuando $T_{\text{bat}} < T_{\text{veh}}$, las emisiones esperadas por kilómetro y la distancia de equilibrio $D^*$ se expresan como:

$$
e_{\text{uso}}^{\text{BEV}} = c_{\text{kWh/km}}\,I_{\text{red}}\,(1 + \lambda_{\text{T\&D}}), \qquad e^{\text{BEV}} = p\,\frac{G + 2B}{k_a T_{\text{veh}}} + (1 - p)\,\frac{G + B}{k_a \min(T_{\text{bat}}, T_{\text{veh}})} + e_{\text{uso}}^{\text{BEV}}
$$

$$
e^{\text{gas}} = \frac{G + B_{\text{Pb}}}{k_a T_{\text{veh}}} + \frac{E_{\text{gas}}}{r_{\text{km/l}}}, \qquad D^* = \frac{B - B_{\text{Pb}}}{e_{\text{uso}}^{\text{gas}} - e_{\text{uso}}^{\text{BEV}}}
$$

Para descomponer la varianza del ahorro $Y = e^{\text{gas}} - e^{\text{BEV}}$ sobre $k = 13$ entradas independientes mediante Hoeffding–Sobol, los índices de primer orden $S_i$ y efecto total $S_{T_i}$ se estiman con las fórmulas de Saltelli (2010) y Jansen (1999) ($N = 8{,}192$, es decir, $N(k + 2) = 122{,}880$ evaluaciones):

$$
S_i = \frac{\mathrm{Var}\big(\mathbb{E}[Y \mid X_i]\big)}{\mathrm{Var}(Y)}, \qquad S_{T_i} = \frac{\mathbb{E}\big[\mathrm{Var}(Y \mid X_{\sim i})\big]}{\mathrm{Var}(Y)}
$$

$$
\hat{V}_i = \frac{1}{N}\sum_{j=1}^{N} f(B)_j\Big[f(A_B^{(i)})_j - f(A)_j\Big], \qquad \hat{E}_{T_i} = \frac{1}{2N}\sum_{j=1}^{N}\Big[f(A)_j - f(A_B^{(i)})_j\Big]^2
$$

El código de Sobol se verifica contra la función analítica de Ishigami ($f = \sin x_1 + 7\sin^2 x_2 + 0.1 x_3^4 \sin x_1$), recuperando $S_1 = 0.314$, $S_2 = 0.442$, $S_3 = 0$ y $S_{T_3} = 0.244$ con error menor a 0.03.

*Implementación y prueba:* [`modelos/riesgo/ciclo_vida.py`](modelos/riesgo/ciclo_vida.py), [`modelos/riesgo/sobol.py`](modelos/riesgo/sobol.py) · `tests/test_weibull.py` (`TestSobol::test_ishigami`, `TestCicloVida::test_caso_a_mano`).

### 4.9 Teledetección ambiental: NDVI, Mann–Kendall y Theil–Sen

Con reflectancia superficial de Landsat 8/9 Colección 2 Nivel 2 ($\rho = 2.75\times 10^{-5}\,\mathrm{DN} - 0.2$ y máscara de nubes `QA_PIXEL`), se obtiene la mediana anual de NDVI en un entorno de $\pm 0.05^\circ$ por sitio minero y se evalúa su tendencia monótona no paramétrica con Mann–Kendall (distribución exacta para $n = 12$) y la pendiente robusta de Theil–Sen (punto de quiebre ~29%):

$$
\mathrm{NDVI} = \frac{\rho_{\text{NIR}} - \rho_{\text{Rojo}}}{\rho_{\text{NIR}} + \rho_{\text{Rojo}}}, \qquad S = \sum_{1 \le i < j \le n} \operatorname{sgn}(x_j - x_i), \qquad \tau = \frac{S}{\binom{n}{2}}, \qquad \hat{m} = \operatorname{mediana}_{i < j}\!\left(\frac{x_j - x_i}{j - i}\right)
$$

*Implementación:* [`modelos/ejecutar_etica.py`](modelos/ejecutar_etica.py), [`etl/descargas.py`](etl/descargas.py).

### 4.10 Segunda vida y convolución de reciclaje retrasado (Línea 2)

Para cada celda de laboratorio que cruza 80% de SoH en $t_{80}$, se calcula su margen relativo hasta 70% de SoH. En la flota, denotando por $p_b$ la fracción de retiros atribuibles a la batería y por $p_{\text{apta}}$ la proporción bootstrap de celdas con $m \ge m_{\min}$:

$$
m = \frac{t_{70} - t_{80}}{t_{80}}, \qquad R_{\text{veh}} = (1 - p_b)R, \qquad R_{\text{2a}} = p_b\,p_{\text{apta}}\,R, \qquad R_{\text{rec}} = p_b\,(1 - p_{\text{apta}})\,R
$$

Si una fracción $\alpha \in \{0, 0.5, 1.0\}$ del volumen apto $R_{\text{aptas}}(y) = R_{\text{veh}}(y) + R_{\text{2a}}(y)$ ingresa a segunda vida con retraso discreto uniforme en $\{d_{\text{bajo}}, \dots, d_{\text{alto}}\}$ (estimado por los cuartiles $Q_{25}\text{–}Q_{75}$ de $m$ multiplicados por la vida mediana nacional de batería: 3–7 años), la masa que llega finalmente a reciclaje en el año $y$ es:

$$
L(y) = R_{\text{rec}}(y) + (1 - \alpha)\,R_{\text{aptas}}(y) + \frac{\alpha}{d_{\text{alto}} - d_{\text{bajo}} + 1}\sum_{d = d_{\text{bajo}}}^{d_{\text{alto}}} R_{\text{aptas}}(y - d)
$$

```mermaid
flowchart LR
  R["Batería retirada del vehículo<br/>(11,356 t en 2035)"] --> Q1{"Tipo HEV"}
  Q1 -- "Sí (~1.3 kWh)" --> RD["Reciclaje directo<br/>1,340 t (11.8%)"]
  Q1 -- "No (BEV / PHEV)" --> Q2{"Causa de retiro"}
  Q2 -- "Fin del vehículo<br/>SoH > 80% (1 - p_b)" --> RV["Reúso / segunda vida<br/>5,305 t (46.7%)"]
  Q2 -- "Degradación batería<br/>SoH ~ 80% (p_b)" --> Q3{"Margen m >= 20%"}
  Q3 -- "Sí (p_apta = 1.00)" --> SV["Segunda vida estacionaria<br/>SoH 80 a 70% · 4,711 t (41.5%)"]
  Q3 -- "No" --> RD
  RV --> DELAY["Retraso 3 a 7 años<br/>según tasa de adopción"]
  SV --> DELAY
  DELAY --> REC["Llegada a reciclaje<br/>0 t/año autorizadas hoy"]
  RD --> REC
```

*Implementación y prueba:* [`modelos/segunda_vida/clasificacion.py`](modelos/segunda_vida/clasificacion.py), [`modelos/ejecutar_reciclaje_retrasado.py`](modelos/ejecutar_reciclaje_retrasado.py), [`etl/semarnat.py`](etl/semarnat.py) · `tests/test_semarnat.py` (8 pruebas).

---

## 5. Marco regulatorio y propuesta de gestión

El análisis jurídico completo y las fuentes primarias se encuentran en [`docs/marco_regulatorio.md`](docs/marco_regulatorio.md) y `docs/fuentes_primarias/`.

| Dimensión | Unión Europea (Reglamento 2023/1542) | México (marco vigente a 2026) | Aporte de este repositorio |
|---|---|---|---|
| Trazabilidad | Pasaporte digital con SoH y estado desde el 18 feb 2027 (art. 77, Anexo XIII) | Principio de trazabilidad en LGPGIR art. 25 (reforma 2026), sin registro federal para manejo especial (art. 33) | Esquema de campos mínimos (química, kWh, SoH, RUL y destino) |
| Responsabilidad extendida del productor (REP) | Obligatoria, incluyendo reutilizadores y remanufacturadores (art. 56) | Incorporada en la Ley General de Economía Circular (DOF 19-01-2026), sin reglamento ni acuerdo para baterías | Volumen proyectado por entidad para dimensionar un acuerdo REP |
| Clasificación jurídica | Categoría específica de batería para vehículo eléctrico | Zona gris entre manejo especial (art. 19 IX, NOM-161) y peligroso por CRETIB (NOM-052); ausente del art. 31 | Evidencia cuantitativa para reforma del art. 31 o NOM dedicada |
| Recuperación de materiales | Litio: 50% (2027) y 80% (2031); Co, Ni y Cu: 90% a 95% (Anexo XII C) | Sin metas vigentes (tres iniciativas en el Congreso en 2025 no promulgadas) | Línea base estatal para metas graduales |
| Contenido reciclado | Mínimo 6% Li, 16% Co y 6% Ni en baterías nuevas en 2031 (art. 8.2) | Sin disposición obligatoria | Proyección de toneladas y MWh retirados por año |
| Capacidad de reciclaje | Instalaciones auditadas con eficiencia de 65% a 70% en peso (art. 71) | 0 t/año autorizadas para litio frente a 2.02 millones t/año para plomo (SEMARNAT) | Brecha estatal calculada (`resultados/brecha/brecha_entidad.csv`) |

### Propuesta de gestión

1. **Acuerdo sectorial de REP para baterías de tracción** al amparo de la Ley General de Economía Circular (2026), con financiamiento de recolección a cargo de armadoras e importadores.
2. **Pasaporte de batería mexicano vinculado al NIV**, con registro interoperable de química, capacidad en kWh, SoH al retiro y destino final (siguiendo el Anexo XIII europeo).
3. **Resolución de la zona gris normativa**, incorporando explícitamente el ion-litio de tracción al artículo 31 de la LGPGIR o expidiendo una NOM técnica para diagnóstico, transporte, segunda vida y reciclaje.
4. **Priorización territorial de capacidad de reciclaje** en Ciudad de México, Estado de México, Jalisco y Nuevo León, que reúnen 56.2% de las bajas proyectadas en 2035.
5. **Regulación de segunda vida entre 80% y 70% de SoH**, estableciendo protocolos de seguridad y diagnóstico para posponer 3–7 años la saturación de reciclaje mientras se instalan plantas.
6. **Atención anticipada en entidades cálidas ($\ge 24\ ^\circ\text{C}$)** como Sinaloa, Yucatán, Campeche, Sonora y Baja California, donde el desgaste térmico adelanta los retiros aproximadamente cinco años.

---

## 6. Auditoría de fuentes, verificación y limitaciones

<details>
<summary><b>Auditoría de las 10 fuentes públicas y 4 correcciones de datos documentadas</b></summary>

| Fuente | Dataset y cobertura | Registros limpios | Uso principal | Limitación conocida |
|---|---|---:|---|---|
| INEGI | RAIAVL ventas mensuales por entidad y tipo (2016–2026) | 12,870 | Curva S, series de tiempo, cohortes, reparto estatal | Subconteo: Chirey y Omoda dejaron de reportar en mayo de 2025 |
| SEMARNAT | Directorios de empresas autorizadas (Rubros 1–14) | 937 | Capacidad de reciclaje y acopio por estado | Capacidad autorizada en papel, no procesada real; clasificación por texto libre |
| CENACE | Generación mensual del SEN por tecnología | 1,386 | Intensidad de carbono de la red (g CO₂e/kWh) | Solo agregado nacional; 3 tecnologías con factor provisional |
| NASA PCoE | Battery Data Set (34 celdas 18650, 2 Ah, 4/24/43 °C) | 2,769 | Weibull con censura, MLP SoH, transferencia térmica | 12 celdas usadas (8 censuradas); 22 excluidas con motivo documentado |
| CALCE (U. Maryland) | Celdas CS2 (6 celdas 1.1 Ah, LiCoO₂, 1C, 25 °C) | 5,663 | Weibull de referencia para la flota (6/6 EoL) | Celdas de electrónica portátil, no paquetes automotrices |
| Oxford | Battery Degradation Dataset 1 (8 celdas Kokam, 40 °C) | 519 | Weibull con censura y validación SoH urbano | 8 celdas (4 censuradas); ciclos parciales Artemis |
| NASA POWER | Temperatura mensual en las 32 capitales (2016–2025) | 4,320 | Factor de aceleración Arrhenius mensual | Reanálisis atmosférico; suaviza extremos térmicos locales |
| USGS | Mineral Commodity Summaries 2026 | 594 | Producción, reservas y comercio de minerales críticos | Escala nacional y anual |
| Landsat 8/9 | Colección 2 Nivel 2 (NDVI anual 2014–2025, 3 minas) | 36 | Tendencia de vegetación (Mann–Kendall / Theil–Sen) | Indicador indirecto; no prueba causalidad minera |
| GREET (Argonne) | Parámetros de ciclo de vida (LFP, NMC111, NMC811) | 4 | Huella de fabricación de batería (56–100 kg/kWh) | Extracción manual; supuestos de EE. UU. |

Complemento: registro de 7 actores de acopio, diagnóstico y exportación de litio en México (`datos/crudo/plantas_litio/plantas_reciclaje_litio_mx.csv`).

**Correcciones aplicadas a los datos originales antes del modelado:**
1. **CALCE:** en los archivos Arbin la columna `Discharge_Capacity(Ah)` acumulaba carga entre ciclos (hasta 56 Ah en celdas de 1.1 Ah). Se reconstruyó la capacidad por ciclo como $Q_c = \max_{t\in c} q(t) - \min_{t\in c} q(t)$.
2. **Oxford:** la primera descarga del archivo `.mat` llegó truncada (47.9 MB). Se detectó inspeccionando los bloques comprimidos `zlib` (el segundo bloque requería 76.9 MB); tras volver a descargarlo, los ocho bloques coinciden exactamente con 266,164,290 bytes.
3. **NASA PCoE:** 25 ciclos sin lectura de capacidad se omitieron sin imputar y 22 de 34 celdas (pruebas a 4 °C, lecturas en cero o capacidad inicial anómala de 0.07 Ah) quedaron documentadas en `resultados/fase3/eol_celdas.csv`.
4. **Landsat:** la escena LC09 del 1 de agosto de 2022 venía corrupta en origen; se registró como sin dato sin contaminar la mediana anual.
</details>

<details>
<summary><b>Verificación automatizada: mapa de las 54 pruebas (pytest y unittest)</b></summary>

| Archivo | Pruebas | Alcance verificado |
|---|---:|---|
| `tests/test_weibull.py` | 24 | Inversión $F \leftrightarrow F^{-1}$, $S + F = 1$, integral de $f$, MLE con y sin censura, sesgo al omitir censura, $\beta$ común con distintas unidades, cobertura bootstrap, detección EoL interpolada e inmunidad a picos, $\mathrm{AF}(25^\circ\text{C})=1$, desigualdad de Jensen, retiro HEV con vehículo, conservación y no negatividad de convolución, recuperación $(k, t_0)$ en Curva S, aprendizaje no lineal y reproducibilidad del MLP, índices analíticos de Ishigami en Sobol y caso manual exacto de LCA. |
| `tests/test_etl_sintetico.py` | 15 | Lectura de formatos ancho y largo de INEGI, rechazo de negativos y columnas inválidas, CENACE y factor implícito, encadenamiento de ciclos CALCE, lectura `.mat` de NASA, parser de Oxford, NASA POWER, trazabilidad obligatoria en GREET, filtrado USGS y validación de rango NDVI. |
| `tests/test_semarnat.py` | 8 | Clasificador textual de litio (positivos y negativos), equivalencia completa de claves INEGI para las 32 entidades, lectura `cp1252` de directorios SEMARNAT, suma conservativa de destinos y margen 80–70%. |
| `tests/test_paquete_y_api.py` | 7 | Configuraciones sin rutas absolutas ni separadores de Windows, reproducibilidad con semilla 42, normalización multiplataforma del manifiesto SHA-256, validez de los 17 JSON de `api-estatica/`, endpoints HTTP de `api/servidor.py` con bloqueo de *path traversal* (`../`) y subcomando `bateria-ve-mx info`. |
</details>

<details>
<summary><b>Preguntas técnicas frecuentes y sustento metodológico</b></summary>

1. **¿Por qué Weibull y no distribución exponencial?** La exponencial implica tasa de falla constante (sin envejecimiento). En los tres conjuntos de laboratorio el IC 90% de $\beta$ excluye a 1, confirmando desgaste creciente.
2. **¿Por qué no descartar las celdas que no llegaron a 80% de SoH?** Descartarlas sesga la estimación hacia las celdas más frágiles y tratarlas como fallas subestima $\hat{\eta}$. La verosimilitud censurada incorpora la información exacta $T_i > c_i$.
3. **¿Cómo se justifica el techo de ventas $s_{\max}$?** No es identificable con datos de inicio de curva (sección 4.4); por ello se reportan tres escenarios (bajo, base y alto). Los retiros a 2030 (~2,137 t) son casi invariantes entre escenarios porque provienen de vehículos ya vendidos.
4. **¿Por qué la LSTM tiene peor desempeño que SARIMA?** Con ~130 observaciones mensuales la red recurrente carece de muestra suficiente para sus parámetros y sobrerreacciona a cambios bruscos de nivel. La selección se basa en error fuera de muestra, no en complejidad del algoritmo.
5. **¿Por qué la intensidad de red tiene $S_T = 0.004$ en Sobol?** Porque en Sobol varía únicamente dentro del rango histórico reciente de CENACE (393–442 g/kWh). Su impacto estructural aparece entre escenarios de política eléctrica, moviendo la reducción de 41% a 67%.
6. **¿Por qué se programó la red neuronal de SoH en NumPy?** Para mantener trazabilidad directa entre las ecuaciones 4.7 y el código auditable sin dependencias externas en el núcleo; la LSTM de ventas sí utiliza PyTorch en el extra `modelos`.
7. **¿Por qué usar 80% de SoH como referencia si las garantías cubren 70%?** El umbral de 80% es la referencia habitual en literatura de planeación de fin de vida. La sensibilidad completa al 70% reduce 16% el volumen de 2035 (9,499 t), sin modificar la existencia de un déficit total de reciclaje.
8. **¿Cómo se contrastan los supuestos de vida vehicular y segunda vida?** Frente a la edad promedio del parque mexicano de 16.2 años (IDF 2025), la mediana modelada de 14 años es conservadora; la duración de segunda vida de 3–7 años es igualmente conservadora frente a reportes de 5–10 años.
9. **¿La caída de NDVI en Cananea demuestra impacto minero?** No. Documenta una reducción significativa de cobertura vegetal (−22.9%, $p < 0.001$), pero sin áreas de control ni datos de precipitación no puede separarse del efecto de la sequía regional.
10. **¿Cómo se valida el resultado si México no publica estadísticas de baterías retiradas?** Validando cada componente por separado (laboratorio, *backtest* anual, origen móvil, 54 pruebas unitarias sobre parámetros conocidos) y reportando escenarios con intervalos de incertidumbre en lugar de pronósticos puntuales.
</details>

### Limitaciones y amenazas a la validez

Organizadas conforme al marco de Shadish, Cook y Campbell (2002):

- **Validez de constructo:** el SoH refleja retención de capacidad (Ah), no resistencia interna ni potencia pico; el análisis de ciclo de vida considera únicamente CO₂e y el NDVI mide verdor superficial de manera indirecta.
- **Validez interna:** la censura en laboratorio se supone no informativa; las tendencias de NDVI carecen de zonas de control y covariables climáticas.
- **Validez externa:** los ensayos provienen de celdas de laboratorio de Estados Unidos y Reino Unido, no de paquetes automotrices con gestión térmica activa en México; se utiliza temperatura ambiental en lugar de temperatura de paquete; CENACE se analiza a nivel nacional; y no existen datos públicos del canal informal ni de vehículos usados importados.
- **Validez de conclusión estadística:** muestras pequeñas de laboratorio (26 celdas en total); cobertura empírica inferior al nominal en los intervalos de PHEV (56.8%) y del ensamble MLP (62–66%); capacidad SEMARNAT autorizada en papel y detectada por texto libre; todos los supuestos sin dato mexicano directo se documentan con rango y fuente bajo la etiqueta `SUPUESTO` en [`modelos/config_fase3.yaml`](modelos/config_fase3.yaml).

---

## 7. Reproducción, estructura del repositorio y API

El proyecto funciona de manera reproducible en Linux, macOS y Windows mediante [`uv`](https://docs.astral.sh/uv/) y dependencias fijadas en `pyproject.toml` y `uv.lock`:

```bash
# 1. Instalar entorno reproducible (núcleo ETL, modelos base, pytest y ruff)
uv sync --frozen --dev

# Extras opcionales según el bloque a ejecutar:
# uv sync --frozen --extra modelos       # statsmodels, lightgbm, torch, matplotlib (fases 4 y 8)
# uv sync --frozen --extra oxford        # lectura de archivos MATLAB v7.3 (mat73)
# uv sync --frozen --extra stac          # descarga NDVI Landsat vía Planetary Computer
# uv sync --frozen --extra docs          # exportación a LaTeX (beautifulsoup4)

# 2. Diagnóstico del entorno, revisión estática y 54 pruebas automatizadas
uv run bateria-ve-mx info
uv run ruff check .
uv run pytest -v

# 3. Ejecución del pipeline mediante la CLI multiplataforma
uv run bateria-ve-mx verificar                 # verifica fuentes crudas y hashes SHA-256
uv run bateria-ve-mx etl                       # limpieza hacia datos/procesado/
uv run bateria-ve-mx modelos                   # fases 3–7, Línea 2, figuras y entregables
uv run bateria-ve-mx modelos --bloque figuras  # regenera las 9 figuras técnicas y 6 editoriales
uv run bateria-ve-mx api --local               # API local de solo lectura en http://127.0.0.1:8000/resumen
```

También puede validarse en un contenedor aislado con Docker o ejecutando cada módulo de forma individual (`python -m modelos.ejecutar_vida_util`, `python -m modelos.ejecutar_figuras_readme`, etc.):

```bash
docker build -t bateria-ve-mx .
docker run --rm bateria-ve-mx
```

### Estructura del repositorio

```text
bateria-ve-mx/
├── pyproject.toml, uv.lock       Definición del paquete (hatchling), CLI y dependencias fijadas
├── .github/workflows/ci.yml      Integración continua en Linux y Windows (ruff, pytest, cobertura y build)
├── Dockerfile                    Entorno aislado Python 3.12 + uv para ejecutar la suite de pruebas
├── config/                       Configuración ETL, fichas, regulación y coordenadas (32 capitales y 3 minas)
├── datos/crudo|procesado|fichas/ Fuentes originales con SHA-256, tablas limpias y fichas de auditoría
├── etl/                          Descarga, limpieza y procesamiento de directorios SEMARNAT (semarnat.py)
├── herramientas/                 CLI multiplataforma (cli.py) y scripts de descarga
├── modelos/                      Implementación matemática por fase y config_fase3.yaml (supuestos con fuente)
│   ├── vida_util/                EoL por celda, Weibull MLE con censura, Arrhenius y simulación de flota
│   ├── ventas/                   Curva S (Fisher–Pry) y 6 modelos de series de tiempo a corto plazo
│   ├── flujo_eol/                Convolución discreta de cohortes (matriz triangular de Toeplitz)
│   ├── soh/                      Red neuronal MLP en NumPy (retropropagación y Adam)
│   ├── riesgo/                   Ciclo de vida CO2e/km (Monte Carlo) e índices de Sobol (Saltelli/Jansen)
│   ├── segunda_vida/             Clasificación 80–70% SoH, bootstrap y destinos estatales
│   └── ejecutar_figuras_readme.py  Generador reproducible de las 6 figuras editoriales del README
├── resultados/                   Tablas CSV/JSON de cada fase, segunda vida, brecha SEMARNAT y sensibilidad 70%
│   └── figuras/                  9 figuras técnicas y subcarpeta readme/ con 6 figuras editoriales
├── docs/                         Propuesta DMAIC, marco legal, fuentes primarias, extenso HTML y LaTeX/PDF
├── index.html y api-estatica/    Sitio estático (tablero) y 17 endpoints JSON de solo lectura
├── api/servidor.py               API HTTP local de solo lectura con filtros y bloqueo de path traversal
└── tests/                        54 pruebas (24 modelos · 15 ETL · 8 Línea 2 · 7 paquete/API)
```

### Sitio estático y API JSON

La raíz del repositorio opera como sitio estático sin servidor ni base de datos (`index.html` y `api-estatica/`):

| Recurso | Enlace |
|---|---|
| Tablero interactivo (raw.githack) | https://raw.githack.com/joelmoralesgutierrez8-lab/bateria-ve-mx/main/index.html |
| Documento extenso técnico (HTML) | https://raw.githack.com/joelmoralesgutierrez8-lab/bateria-ve-mx/main/docs/extenso_bateria_ve_mx.html |
| Índice de la API estática (JSON) | https://raw.githack.com/joelmoralesgutierrez8-lab/bateria-ve-mx/main/api-estatica/index.json |
| GitHub Pages | https://joelmoralesgutierrez8-lab.github.io/bateria-ve-mx/ |

<details>
<summary><b>Catálogo de los 17 endpoints JSON, ejemplo de consumo y despliegue estático</b></summary>

Base: `https://raw.githack.com/joelmoralesgutierrez8-lab/bateria-ve-mx/main/api-estatica/`

| Endpoint | Contenido |
|---|---|
| `resumen.json` | Cifras clave: toneladas retiradas, Línea 2 (2035) y CO₂e/km |
| `retiros.json` | Baterías retiradas 2016–2040 (unidades, MWh, toneladas; P5/P50/P95; tres escenarios) |
| `ventas.json` | Proyección anual de ventas BEV, PHEV y HEV por escenario |
| `vida-flota.json` · `weibull.json` | Weibull de flota por entidad y Weibull de laboratorio con censura |
| `co2.json` · `escenarios-red.json` · `sobol.json` · `ndvi.json` | Monte Carlo CO₂e, escenarios de red, índices de Sobol y NDVI satelital |
| `retiros-por-clima.json` | Toneladas en 2035 por entidad frente a temperatura media |
| `segunda-vida.json` · `segunda-vida-entidad.json` | Destinos: reúso (>80%), segunda vida (80–70%) y reciclaje directo |
| `reciclaje-retrasado.json` | Toneladas que llegan a reciclaje según tasa de adopción de segunda vida (0, 50 y 100%) |
| `brecha-reciclaje.json` · `litio-autorizaciones.json` | Bajas estatales frente a capacidad autorizada ante SEMARNAT |
| `sensibilidad-umbral-70.json` | Retiros comparados con umbral de 80% frente a 70% de SoH |

```js
const base = "https://raw.githack.com/joelmoralesgutierrez8-lab/bateria-ve-mx/main/";
const datos = await (await fetch(base + "api-estatica/resumen.json")).json();
console.log(datos.co2_g_km.reduccion_pct_p50); // 45.4
```

```html
<iframe src="https://raw.githack.com/joelmoralesgutierrez8-lab/bateria-ve-mx/main/index.html"
        width="100%" height="720" style="border:0" loading="lazy"
        title="Baterías de VE en México"></iframe>
```

Para publicar en Vercel, Netlify, Render, Cloudflare Pages o GitHub Pages: repositorio `https://github.com/joelmoralesgutierrez8-lab/bateria-ve-mx`, rama `main`, preset `Other / Static HTML`, directorio raíz `./`, comando de compilación vacío y entrada `index.html` (`.nojekyll` está incluido). Después de regenerar resultados, ejecutar `python -m modelos.generar_api_estatica` antes de subir cambios.
</details>

---

## 8. Autoría y criterios de trabajo

- **Autor:** Joel Morales Gutierrez · Instituto Politécnico Nacional (Licenciatura en Ciencia de Datos e Ingeniería en Sistemas Automotrices).
- **Criterios del repositorio:** código Python reproducible con semilla fija `42`, rutas relativas portables, verificación SHA-256 de fuentes crudas, ausencia de datos inventados, intervalos de incertidumbre en todo resultado y reporte explícito cuando un modelo simple supera a uno complejo.
